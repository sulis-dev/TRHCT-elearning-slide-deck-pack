---
name: care-elearning-slide-decks
description: Package, extract, and hand off a bundled adult health and social care e-learning course dataset for slide-deck generation. Use when an agent needs ready-made course content, slide outlines, speaker notes, quiz questions, or a Claude Code/agent-ready bundle for building decks from the Your Care Training Solutions course pack.
---

# Care Elearning Slide Decks

Use this skill to hand another agent a ready-made care e-learning dataset instead of rewriting course content from scratch.

## Workflow

1. Read `references/course-catalog.md` to choose the course or set of courses needed.
2. Use `scripts/extract_course.py --list` or `--course-id <id>` to inspect or extract a single course from `assets/data/all_courses.yaml`.
3. If another agent needs separate files, run `scripts/split_courses.py --outdir <dir>` to create one YAML file per course.
4. Use `assets/data/SLIDE_DECK_AGENT_PROMPT.md` as the base instruction for the deck-building agent.
5. Require the deck-building agent to use **Higgsfield MCP and Skills** for slide imagery, icons and animated motion graphics rather than relying on bland default visuals.
6. Hand over either:
   - one extracted course YAML for single-deck generation, or
   - the full `assets/data/all_courses.yaml` bundle plus the prompt for batch work.

## What is bundled

- `assets/data/all_courses.yaml` — master dataset
- `assets/data/course_manifest.json` — compact manifest
- `assets/data/cluster_*.yaml` — grouped course packs
- `assets/data/COURSE_SCHEMA.md` — output schema
- `assets/data/SLIDE_DECK_AGENT_PROMPT.md` — base prompt for the next agent
- `assets/data/ASSESSMENT_SPEC.md` — assessment rules for LMS or deck-builder implementation
- `assets/data/INTERACTIVITY_SPEC.md` — interaction and engagement requirements for the finished e-learning

## Expected course structure

Each course document already includes:
- course metadata
- source policy references
- learning objectives
- slide-by-slide structure
- speaker notes
- suggested visuals
- 20 multiple-choice quiz questions
- compliance notes
- a handoff prompt
- enough quiz structure to support a random 5-question assessment flow

## Handoff rules

- Prefer giving the next agent a single extracted course file unless it is explicitly doing batch generation.
- Keep UK English.
- Preserve course ids and slide order.
- Do not invent extra legal or clinical claims beyond the supplied dataset.
- Prefer community and domiciliary care visuals over hospital-only imagery unless the course topic requires otherwise.
- For Claude Code builds, require Higgsfield MCP and Skills for images, icons and animated motion graphics.
- Default to interactive e-learning, not static slides: include click-to-reveal, matching, drag-and-drop, hotspot or mini-check interactions where the platform supports them.

## Resources

### references/
- `references/course-catalog.md` — quick list of bundled course ids and titles

### scripts/
- `scripts/extract_course.py` — list or extract course documents from the master YAML bundle
- `scripts/split_courses.py` — create one YAML file per course

### assets/
- `assets/data/` — dataset and handoff files for downstream agents
