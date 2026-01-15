# Voice System Architecture

## Overview

This voice system captures and replicates authentic founder voice for AI-powered content creation. The system extracts voice elements from source material, consolidates them into a searchable database, and provides style guides for each output format.

## System Layers

```
VoiceSystem/
├── L1_Raw/                    # Source transcripts (raw material)
│   ├── Podcasts/              # Podcast episode transcripts
│   ├── LinkedIn/              # Social media posts
│   ├── Calls/                 # Meeting transcripts
│   └── [Other]/               # Additional sources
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

### Layer Definitions

| Layer | Purpose | When to Use |
|-------|---------|-------------|
| **L1_Raw** | Unprocessed source material | Reference only; source of truth |
| **L2_Extractions** | Structured extractions per source | Quality review, traceability |
| **L3_Consolidated** | Merged database by category | Semantic search, content creation |
| **L4_Core** | Curated essential elements | Always loaded for every task |

---

## Voice Components

The system extracts five core voice elements from all source material:

### 1. Stances

Contrarian beliefs and positions that differentiate the founder from conventional wisdom.

**Structure:**
```markdown
### [Stance Title]

**Conventional Wisdom:** [What most people believe]

**Position:** [The contrarian view]

**Why:** [Reasoning and evidence]

**Source:** [Episode/post reference]
```

**Example:**
```markdown
### Revenue Goals Should Scare You

**Conventional Wisdom:** Set achievable goals so you don't get discouraged.

**Position:** Safe goals create safe businesses. Your goal should scare you a little.

**Why:** The psychology of low goals creates a ceiling effect. What changes when you 2x your target is your thinking and actions.

**Source:** Podcast Episode 67
```

### 2. Stories

Personal narratives with emotional arc that illustrate concepts.

**Structure:**
```markdown
### [Story Title]

**Type:** [client example | personal | industry]

**Summary:** [1-2 sentence overview]

**Key Details:** [Specific details that make it memorable]

**Lesson:** [What this illustrates]

**Source:** [Episode/post reference]
```

### 3. Frameworks

Mental models, methodologies, and structured approaches.

**Structure:**
```markdown
### [Framework Name]

**Purpose:** [What problem it solves]

**Components:**
1. [Step/element 1]
2. [Step/element 2]
3. [Step/element 3]

**When to Use:** [Context for application]

**Source:** [Episode/post reference]
```

### 4. Metaphors

Recurring analogies and comparisons.

**Structure:**
```markdown
### [Metaphor Phrase]

**Meaning:** [What it represents]

**Usage Context:** [When founder uses this]

**Source:** [Episode/post reference]
```

### 5. Quotes

Signature phrases and memorable expressions.

**Structure:**
```markdown
### "[Exact quote]"

**Context:** [When/why they say this]

**Category:** [affirmation | teaching | challenge | hook]

**Source:** [Episode/post reference]
```

---

## Processing Pipeline

### Phase 1: Collection

Gather raw source material:
- Podcast transcripts
- LinkedIn posts
- Blog content
- Client call transcripts
- Workshop recordings
- Guest podcast appearances

### Phase 2: Extraction

For each source:
1. Run extraction agent
2. Output structured JSON/MD to L2
3. Quality review
4. Fix hallucinations

### Phase 3: Consolidation

1. Merge all L2 extractions
2. Deduplicate similar items
3. Organize into L3 category files
4. Add source attribution
5. Tag for searchability

### Phase 4: Curation

1. Review L3 for essential elements
2. Select top items per category
3. Document in L4 CORE.md
4. Validate: Does this capture the voice?

### Phase 5: Style Guide Development

1. Define voice DNA formula
2. Document characteristics
3. Create output-specific guides
4. Test with sample content

---

## Usage Pattern

For any content creation task:

1. **Always load:** L4_Core/CORE.md
2. **Query:** L3 database based on topic
3. **Reference:** Relevant style guide for output format
4. **Verify:** Output matches voice characteristics

---

## Quality Standards

### Extraction Quality

- Confidence score 3+ only (1-5 scale)
- Source location required for all items
- Verbatim quotes only (no paraphrasing)
- Speaker context maintained

### Database Quality

- All items have source attribution
- No duplicates without differentiation
- Tags enable semantic search
- Regular review for accuracy

### Output Quality

- Matches voice DNA formula
- No AI tells present
- Passes voice audit checklist
- Client would recognize as "them"
