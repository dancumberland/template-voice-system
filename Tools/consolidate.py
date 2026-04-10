#!/usr/bin/env python3
"""
Voice Consolidation (L2 → L3)
Merges all L2 extractions into consolidated category files.

Usage: python3 consolidate.py
"""

import glob
import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
L2_DIR = PROJECT_ROOT / "VoiceSystem" / "L2_Extractions"
L3_DIR = PROJECT_ROOT / "VoiceSystem" / "L3_Consolidated"
CATEGORIES = ["Stances", "Stories", "Frameworks", "Metaphors", "Quotes"]


def parse_extraction(filepath):
    with open(filepath) as f:
        content = f.read()

    source = Path(filepath).stem
    result = {cat: [] for cat in CATEGORIES}
    current_cat = None
    current_lines = []

    for line in content.split('\n'):
        stripped = line.strip().lstrip('#').strip()
        if stripped in CATEGORIES:
            if current_cat and current_lines:
                text = '\n'.join(current_lines).strip()
                if text:
                    result[current_cat].append({'source': source, 'text': text})
            current_cat = stripped
            current_lines = []
            continue

        if current_cat and line.startswith('### '):
            if current_lines:
                text = '\n'.join(current_lines).strip()
                if text:
                    result[current_cat].append({'source': source, 'text': text})
            current_lines = [line]
            continue

        if stripped in ('Grounding Verification', 'Extraction Notes'):
            if current_cat and current_lines:
                text = '\n'.join(current_lines).strip()
                if text:
                    result[current_cat].append({'source': source, 'text': text})
            current_cat = None
            current_lines = []
            continue

        if current_cat:
            current_lines.append(line)

    if current_cat and current_lines:
        text = '\n'.join(current_lines).strip()
        if text:
            result[current_cat].append({'source': source, 'text': text})

    return result


def consolidate():
    files = sorted(glob.glob(str(L2_DIR / "*.md")))
    if not files:
        print("No L2 extractions found.")
        return

    all_items = {cat: [] for cat in CATEGORIES}
    for f in files:
        for cat, items in parse_extraction(f).items():
            all_items[cat].extend(items)

    L3_DIR.mkdir(parents=True, exist_ok=True)
    for cat in CATEGORIES:
        if not all_items[cat]:
            continue
        path = L3_DIR / f"{cat.lower()}.md"
        sources = len(set(i['source'] for i in all_items[cat]))
        content = f"# {cat} Database\n\nFrom {sources} sources. Total: {len(all_items[cat])}\n\n---\n\n"
        for item in all_items[cat]:
            content += item['text'] + f"\n\n**Source:** {item['source']}\n\n---\n\n"
        with open(path, 'w') as f:
            f.write(content)
        print(f"  {cat}: {len(all_items[cat])} items")

    print(f"\nConsolidated to {L3_DIR}/")


if __name__ == "__main__":
    consolidate()
