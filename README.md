# TRHCT E-Learning Slide Deck Pack

Policy-grounded adult health and social care course content for building e-learning slide decks.

## What is in this repo

- **20 course YAML files** in `courses/`
- **Master multi-document YAML bundle** in `assets/data/all_courses.yaml`
- **Course manifest** in `assets/data/course_manifest.json`
- **Clustered bundles** for grouped handoff in `assets/data/cluster_*.yaml`
- **Slide-deck handoff prompt** in `assets/data/SLIDE_DECK_AGENT_PROMPT.md`
- **Assessment rules** in `assets/data/ASSESSMENT_SPEC.md`
- **Interactivity requirements** in `assets/data/INTERACTIVITY_SPEC.md`
- **Schema** in `assets/data/COURSE_SCHEMA.md`
- **Helper scripts** to list, extract, or split courses

## Course coverage

This pack currently contains 20 UK adult social care courses including safeguarding, mental capacity, dignity, confidentiality, infection control, moving and handling, nutrition, dementia, end of life care, medication, pressure ulcer prevention, catheter care, PBS, food hygiene, first aid, fire safety, lone working, health and safety, and incident reporting.

## Quiz format

Each course includes:

- slide-by-slide structure
- speaker notes
- suggested visuals
- compliance notes
- **20 multiple-choice questions**

Assessment target:

- **5 random questions per attempt**
- **80% pass mark**
- **4 answer options per question**
- **1 correct answer**
- **reshuffle on retake where supported**

Engagement target:

- interactive learning moments throughout the module
- click-to-reveal content blocks
- matching / sequencing / drag-and-drop where supported
- mini knowledge checks between sections
- custom visuals, icons and motion graphics via **Higgsfield MCP and Skills** for Claude Code builds

See `assets/data/ASSESSMENT_SPEC.md` and `assets/data/INTERACTIVITY_SPEC.md`.

## Quick use

List courses:

```bash
python3 scripts/extract_course.py --list
```

Extract one course:

```bash
python3 scripts/extract_course.py --course-id safeguarding-adults
```

Split the master bundle:

```bash
python3 scripts/split_courses.py --outdir out/courses
```

## Notes

- UK English throughout
- Written for adult social care / domiciliary care context
- Grounded in source policy references bundled into each course YAML
- Intended for interactive e-learning, not static decks
