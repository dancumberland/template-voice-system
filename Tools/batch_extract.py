#!/usr/bin/env python3
"""
Voice Extraction Pipeline - Anthropic Batch API
Reads L1 transcripts, sends them through the extraction agent prompt,
and saves structured extractions to L2_Extractions/.

Usage:
    python3 batch_extract.py              # Submit batch
    python3 batch_extract.py --status     # Check batch status
    python3 batch_extract.py --retrieve   # Download results

Requires: ANTHROPIC_API_KEY environment variable
"""

import os
import sys
import json
import glob
import time
from pathlib import Path

try:
    import anthropic
except ImportError:
    print("Install anthropic SDK: pip install anthropic")
    sys.exit(1)

# Paths - relative to project root
PROJECT_ROOT = Path(__file__).parent.parent
L1_DIR = PROJECT_ROOT / "VoiceSystem" / "L1_Raw" / "Podcasts"
L2_DIR = PROJECT_ROOT / "VoiceSystem" / "L2_Extractions"
BATCH_STATE_FILE = PROJECT_ROOT / "Tools" / "batch_state.json"

# Load extraction agent prompt
AGENT_PROMPT_FILE = PROJECT_ROOT / "Tools" / "EXTRACTION_AGENT.md"


def load_system_prompt():
    """Load the extraction agent system prompt."""
    if AGENT_PROMPT_FILE.exists():
        with open(AGENT_PROMPT_FILE) as f:
            return f.read()
    else:
        print(f"Warning: {AGENT_PROMPT_FILE} not found. Using default prompt.")
        return "Extract voice elements (stances, stories, frameworks, metaphors, quotes) from this transcript."


def get_transcripts():
    """Get all transcript files from L1 subdirectories."""
    files = []
    for ext in ['*.txt', '*.md']:
        files.extend(glob.glob(str(L1_DIR / "**" / ext), recursive=True))
    
    transcripts = {}
    for f in sorted(files):
        name = Path(f).stem
        with open(f, 'r') as fh:
            content = fh.read().strip()
        if content and len(content) > 100:
            transcripts[name] = content
    return transcripts


def submit_batch():
    """Submit all transcripts as a batch to Anthropic API."""
    client = anthropic.Anthropic()
    system_prompt = load_system_prompt()
    transcripts = get_transcripts()

    if not transcripts:
        print("No transcripts found in L1. Add transcripts first.")
        sys.exit(1)

    existing = {Path(f).stem for f in glob.glob(str(L2_DIR / "*.md"))}
    to_process = {k: v for k, v in transcripts.items() if k not in existing}

    if not to_process:
        print("All transcripts already extracted.")
        sys.exit(0)

    print(f"Found {len(to_process)} transcripts to extract (skipping {len(existing)} existing)")

    requests = []
    for name, content in to_process.items():
        word_count = len(content.split())
        requests.append({
            "custom_id": name,
            "params": {
                "model": "claude-sonnet-4-6",
                "max_tokens": 8192,
                "system": system_prompt,
                "messages": [{
                    "role": "user",
                    "content": f"Extract voice elements from this transcript.\n\nSource: {name}\nWords: ~{word_count}\n\n---\n\n{content}"
                }]
            }
        })

    print(f"Submitting batch of {len(requests)} requests...")
    batch = client.messages.batches.create(requests=requests)

    state = {
        "batch_id": batch.id,
        "submitted_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "num_requests": len(requests),
        "status": batch.processing_status
    }
    with open(BATCH_STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2)

    print(f"Batch ID: {batch.id}")
    print(f"Status: {batch.processing_status}")
    print(f"Run with --status to check, --retrieve when done.")


def check_status():
    """Check batch processing status."""
    with open(BATCH_STATE_FILE) as f:
        state = json.load(f)
    
    client = anthropic.Anthropic()
    batch = client.messages.batches.retrieve(state["batch_id"])
    counts = batch.request_counts

    print(f"Batch: {batch.id}")
    print(f"Status: {batch.processing_status}")
    print(f"Succeeded: {counts.succeeded} | Errored: {counts.errored} | Processing: {counts.processing}")


def retrieve_results():
    """Download and save batch results to L2."""
    with open(BATCH_STATE_FILE) as f:
        state = json.load(f)

    client = anthropic.Anthropic()
    batch = client.messages.batches.retrieve(state["batch_id"])

    if batch.processing_status != "ended":
        print(f"Not complete yet: {batch.processing_status}")
        sys.exit(1)

    L2_DIR.mkdir(parents=True, exist_ok=True)
    succeeded = failed = 0

    for result in client.messages.batches.results(state["batch_id"]):
        if result.result.type == "succeeded":
            with open(L2_DIR / f"{result.custom_id}.md", 'w') as f:
                f.write(result.result.message.content[0].text)
            succeeded += 1
        else:
            failed += 1
            print(f"  FAILED: {result.custom_id}")

    print(f"Done: {succeeded} saved, {failed} failed → {L2_DIR}")


if __name__ == "__main__":
    if "--status" in sys.argv:
        check_status()
    elif "--retrieve" in sys.argv:
        retrieve_results()
    else:
        submit_batch()
