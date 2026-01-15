# L2 Extractions

This directory contains structured extractions from each L1 source.

## Purpose

L2 extractions transform raw content into structured voice elements that can be:
- Quality reviewed
- Traced back to source
- Merged into L3 database

## File Format

Each extraction follows this naming:

```
YYMMDD-Source-Topic.extraction.md
```

(Same base name as L1 source with `.extraction.md` extension)

## Extraction Structure

```markdown
# Extraction: [Source Filename]

**Source:** L1_Raw/[path]/[filename].md
**Extracted:** [Date]
**Word Count:** [X words]

---

## Stances

### [Stance 1 Title]

**Conventional Wisdom:** ...
**Position:** ...
**Why:** ...
**Verbatim Quote:** "..."
**Location:** [paragraph/timestamp]
**Confidence:** [1-5]

---

## Stories

### [Story 1 Title]

**Type:** ...
**Summary:** ...
**Key Details:** ...
**Lesson:** ...
**Location:** [paragraph/timestamp]
**Confidence:** [1-5]

---

## Frameworks

[Same pattern]

---

## Metaphors

[Same pattern]

---

## Quotes

[Same pattern]

---

## Extraction Notes

[Any context or observations about this source]
```

## Quality Standards

### Confidence Scoring

| Score | Meaning | Action |
|-------|---------|--------|
| 5 | Explicit, verbatim | Include |
| 4 | Clear, minor inference | Include |
| 3 | Reasonable inference | Include |
| 2 | Significant inference | Review carefully |
| 1 | Speculation | Exclude |

**Only include items with confidence 3+**

### Grounding Requirements

Every extracted item must have:
- Verbatim quote or clear reference
- Location in source (paragraph, timestamp)
- No hallucinated content

### Extraction Density Guidelines

| Source Length | Stances | Stories | Quotes |
|---------------|---------|---------|--------|
| < 1000 words | 0-1 | 0 | 0-2 |
| 1000-3000 words | 1-3 | 0-1 | 1-4 |
| 3000-6000 words | 2-5 | 1-2 | 2-6 |
| 6000+ words | 3-8 | 1-4 | 3-10 |

## Processing

1. Run extraction agent on L1 source
2. Output to this directory
3. Quality review extraction
4. Fix any issues
5. Mark as ready for L3 merge
