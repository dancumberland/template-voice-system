# Voice System Setup Checklist

Step-by-step guide for setting up a new voice system.

---

## Phase 1: Project Setup

- [ ] Clone template to client project folder
- [ ] Update `PROJECT_CONFIG.md` with client details
- [ ] Define target outputs (what content types?)
- [ ] Identify source material to collect

---

## Phase 2: Source Collection (L1)

### Common Sources

- [ ] **Podcast episodes** - Transcripts of solo episodes
- [ ] **Guest appearances** - Transcripts from other podcasts
- [ ] **Blog posts** - Written content
- [ ] **LinkedIn posts** - Social content
- [ ] **Client calls** - Meeting transcripts (with permission)
- [ ] **Workshops/webinars** - Teaching content
- [ ] **Books/courses** - Long-form content
- [ ] **Email newsletters** - Direct communication

### Collection Methods

| Source | Method |
|--------|--------|
| Podcast transcripts | Scrape from website or transcription service |
| LinkedIn posts | Manual export or scraping tool |
| Client calls | Export from Fireflies/Fathom/TLDV |
| Blog posts | Scrape or export from CMS |

### Quality Standards

- Minimum 10 substantial sources for basic system
- 50+ sources for robust system
- Prioritize content where client is "most themselves"

---

## Phase 3: Voice Extraction (L1 → L2)

For each source document:

- [ ] Run extraction agent on source
- [ ] Output structured extraction to `L2_Extractions/`
- [ ] Quality review extraction
- [ ] Fix any hallucinations or errors

### Extraction Output

Each L2 extraction should contain:

```json
{
  "source": "filename.md",
  "stances": [...],
  "stories": [...],
  "frameworks": [...],
  "metaphors": [...],
  "quotes": [...]
}
```

---

## Phase 4: Consolidation (L2 → L3)

- [ ] Merge all L2 extractions
- [ ] Deduplicate similar items
- [ ] Organize by category into L3 files:
  - [ ] `stances.md`
  - [ ] `stories.md`
  - [ ] `frameworks.md`
  - [ ] `metaphors.md`
  - [ ] `quotes.md`
- [ ] Add source attribution to all items
- [ ] Tag items for searchability

---

## Phase 5: Curation (L3 → L4)

- [ ] Review L3 database for essential elements
- [ ] Select top items for each category:
  - [ ] 5-10 Core Stances
  - [ ] 5-10 Signature Stories
  - [ ] 5-10 Core Frameworks
  - [ ] 5-10 Signature Metaphors
  - [ ] 10-15 Signature Quotes
- [ ] Document in `L4_Core/CORE.md`
- [ ] Test: Does this capture the essential voice?

---

## Phase 6: Style Guide Development

### Core Voice Guide

- [ ] Define Voice DNA formula (percentages)
- [ ] Document tone characteristics
- [ ] List language patterns (preferred/avoid)
- [ ] Identify AI tells to prevent
- [ ] Create voice calibration for different contexts

### Output-Specific Guides

For each target output:

- [ ] Define format specifications
- [ ] Create structure template
- [ ] Document voice calibration for this output
- [ ] Add examples/exemplars
- [ ] List do's and don'ts

---

## Phase 7: Testing & Validation

- [ ] Generate sample content using the system
- [ ] Client review for voice accuracy
- [ ] Iterate on style guides based on feedback
- [ ] Document any adjustments needed
- [ ] Finalize system for production use

---

## Phase 8: Handoff

- [ ] Document how to use the system
- [ ] Train client/team on voice system
- [ ] Establish maintenance process for new content
- [ ] Set up periodic L4 review cycle

---

## Maintenance

### Ongoing

- Add new source material to L1 as created
- Periodically extract and merge to L3
- Quarterly review of L4 Core

### When to Update L4

- Client voice has evolved
- New signature elements emerge
- Existing elements no longer accurate
