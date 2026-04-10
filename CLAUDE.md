# Voice System Project

## Architecture

This project captures and replicates a founder's authentic voice using a 4-layer extraction pipeline.

```
VoiceSystem/
├── L1_Raw/                    # Source transcripts (raw material)
│   ├── Podcasts/              # Episode transcripts
│   ├── LinkedIn/              # Scraped posts
│   └── ClientCalls/           # Call transcripts
├── L2_Extractions/            # Per-source structured extractions
├── L3_Consolidated/           # Merged, deduplicated database
│   ├── stances.md             # Contrarian positions
│   ├── stories.md             # Personal narratives
│   ├── frameworks.md          # Mental models & methodologies
│   ├── metaphors.md           # Recurring analogies
│   └── quotes.md              # Signature phrases
└── L4_Core/
    └── CORE.md                # Essential voice DNA (always loaded)
```

## Voice Components

The system extracts 5 elements from all source material:

| Component | What | Example |
|-----------|------|---------|
| **Stances** | Contrarian beliefs | "Your offer shouldn't need explaining" |
| **Stories** | Narratives with emotional arc | Client transformation, personal journey |
| **Frameworks** | Methodologies, step-by-step | The Hell Yes Offer framework |
| **Metaphors** | Recurring analogies | "Money on the table" |
| **Quotes** | Signature phrases | "Hell Yes!" |

## File Naming

All source files follow: `YYMMDD-Source-Topic.md`

Examples:
- `251023-GuestEp-NathanBarry.md`
- `240422-LinkedIn-HellYesOffer.md`

## Pipeline

```
1. Collect sources → L1_Raw/
2. Extract (Tools/EXTRACTION_AGENT.md) → L2_Extractions/
3. Consolidate → L3_Consolidated/
4. Curate → L4_Core/CORE.md
```

## Tools

| Script | Purpose | Usage |
|--------|---------|-------|
| `Tools/EXTRACTION_AGENT.md` | System prompt for extraction | Used by batch_extract.py |
| `Tools/batch_extract.py` | Anthropic Batch API extraction | `python3 batch_extract.py` |
| `Tools/consolidate.py` | L2 → L3 merge + dedup | `python3 consolidate.py` |
| `Tools/transcribe_all.sh` | Batch audio transcription | `bash transcribe_all.sh` |
| `Tools/sources_schema.json` | Episode manifest schema | Reference |

## Quality Standards

- **Confidence ≥ 3** — only include high-confidence extractions
- **Verbatim quotes only** — never paraphrase the founder
- **Source attribution** — every item traces back to L1 source
- **Grounding verification** — each extraction includes 3 proof quotes

## Usage

For content creation:
1. Always load `L4_Core/CORE.md`
2. Query L3 database for topic-relevant items
3. Reference relevant StyleGuide for output format
4. Verify output matches voice characteristics
