# Voice System Template

A reusable template for building AI-powered voice systems that capture and replicate a founder's authentic voice.

## Overview

This system extracts voice elements from source material, consolidates them into a searchable database, and provides style guides for consistent content creation across multiple outputs.

## Quick Start

1. **Clone this template** to your client project
2. **Customize** `PROJECT_CONFIG.md` with client details
3. **Collect** source material into `VoiceSystem/L1_Raw/`
4. **Extract** voice elements using the extraction agent
5. **Consolidate** into L3 database
6. **Curate** essential elements into L4 Core
7. **Develop** output-specific style guides

## Directory Structure

```
voice-system-template/
├── README.md                      # This file
├── PROJECT_CONFIG.md              # Client-specific configuration
├── SETUP_CHECKLIST.md             # Step-by-step setup guide
├── VoiceSystem/
│   ├── ARCHITECTURE.md            # System documentation
│   ├── L1_Raw/                    # Raw source material
│   │   └── README.md              # Source organization guide
│   ├── L2_Extractions/            # Per-source extractions
│   │   └── README.md              # Extraction format guide
│   ├── L3_Consolidated/           # Merged database
│   │   ├── stances.md             # Contrarian positions
│   │   ├── stories.md             # Personal narratives
│   │   ├── frameworks.md          # Mental models
│   │   ├── metaphors.md           # Recurring analogies
│   │   └── quotes.md              # Signature phrases
│   └── L4_Core/
│       └── CORE.md                # Essential voice DNA
├── StyleGuides/
│   ├── Core_Voice.md              # Master voice profile
│   └── [Output]_Style.md          # Output-specific guides
└── Tools/
    └── EXTRACTION_AGENT.md        # Voice extraction prompt
```

## System Layers

| Layer | Purpose | Contents |
|-------|---------|----------|
| **L1** | Raw sources | Transcripts, posts, content |
| **L2** | Extractions | Structured data per source |
| **L3** | Database | Merged, deduplicated elements |
| **L4** | Core | Curated essentials (always load) |

## Voice Components

The system extracts five core elements:

1. **Stances** - Contrarian beliefs and positions
2. **Stories** - Personal narratives with emotional arc
3. **Frameworks** - Mental models and methodologies
4. **Metaphors** - Recurring analogies
5. **Quotes** - Signature phrases

## Usage

For any content creation task:

1. **Always load:** `L4_Core/CORE.md`
2. **Query:** L3 database based on topic
3. **Reference:** Relevant style guide for output format
4. **Verify:** Output matches voice characteristics

## Customization

Each client needs:

1. **Voice characteristics** defined in `Core_Voice.md`
2. **Output-specific guides** for each content type
3. **Populated L3 database** from their content
4. **Curated L4 Core** with essential elements

## Credits

Template developed by Dan Cumberland Labs.
