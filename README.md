# Western Fantasy Literature

An agent skill for planning, drafting, and revising Western fantasy fiction in Chinese and English. It covers six subgenres, five modifiers, and the reference material needed for worldbuilding, magic systems, characters, plot, prose, content boundaries, and revision.

## What it covers

- **Subgenres:** high/epic fantasy, grimdark, sword and sorcery, magical academy, portal fantasy, and fairy tale.
- **Modifiers:** dark, low, mythic, gaslamp/flintlock, and romantasy.
- **Languages:** Chinese and English prose, with a shared series bible for bilingual projects.
- **Artifacts:** premise, setting brief, character sheets, outline, chapter map, prose, revision report, and continuity ledger.
- **Checks:** a Python script for length, punctuation, placeholder text, overlong setting paragraphs, and outline-shaped output.

## Installation

Copy this repository into a skills directory your agent reads. The agent loads `SKILL.md` from the repository root.

For Claude Code, for example:

```bash
git clone https://github.com/Rj-Cui/skill-write.git ~/.claude/skills/western-fantasy-literature
```

The skill works with agents that support the Agent Skills layout: a `SKILL.md` with YAML front matter plus supporting files. Python 3 is required only for the optional prose checker.

## Examples

### 1. Draft a chapter opening

**Request**

> Write the opening of an English high-fantasy chapter, 900–1100 words. The protagonist is a bell-founder, magic comes from bell sounds, and the content level is PG-13.

**Output**

- The brief is recorded as English, high fantasy, chapter opening, close third, PG-13.
- `chapter-01.md` is written as scene prose, with a concrete goal and obstacle early, a bell-magic cost on the page, and a closing turn.
- Running the checker with `--min-words 900 --max-words 1100 --strict` returns `pass`.

### 2. Build a setting and magic system

**Request**

> Design the setting and magic system for a grimdark novel where bells bind spirits. Give me three factions and one cost that shapes daily life.

**Output**

- `brief.md` and `setting.md`.
- A magic-system entry covering source, access, cost, limits, failure modes, detection, countermeasures, institutions, economy, and sensory signature.
- Three factions with separate wants, fears, methods, and costs.
- One concrete daily-life detail tied to the magic's price.

### 3. Revise a chapter

**Request**

> Check chapter 3 for continuity errors, passive protagonists, and translationese, then revise it.

**Output**

- A deterministic checker run against the chapter.
- `revision-report.md` working through canon, character, plot, world, prose, content boundaries, and delivery, with pass / fix / waived marks.
- A revised chapter, plus updates to the series bible for names, dates, magic rules, injuries, and knowledge states.

## Repository contents

| Path | Purpose |
|---|---|
| `SKILL.md` | Entry point and core contracts |
| `references/subgenres/` | Conventions for the six subgenres |
| `references/modifiers.md` | Texture modifiers, pairings, diagnostics |
| `references/worldbuilding.md` | Setting brief and magic-system checklist |
| `references/characters.md` | Character sheets, arcs, cast functions |
| `references/plot-structure.md` | Premise, nine-beat sheet, scene and chapter engines |
| `references/prose-zh.md` | Chinese prose guide |
| `references/prose-en.md` | English prose guide |
| `references/anti-patterns.md` | Diagnostic patterns with bad and better examples |
| `references/content-boundaries.md` | PG-13/R rules and sensitive portrayals |
| `references/revision.md` | Revision checklist and report template |
| `references/series-bible.md` | Bilingual continuity and glossary template |
| `references/sources.md` | Sources and provenance |
| `scripts/check_prose.py` | Deterministic prose checker |
| `tests/` | Checker tests and manual smoke/negative specs |

Chinese passages in the references and tests are kept where Chinese prose is the subject or the input. Explanatory text and headings are in English.

## Running the checker

```bash
python scripts/check_prose.py --file chapter-01.md --lang en \
  --min-words 1500 --max-words 3000 --strict

python scripts/check_prose.py --file chapter-01.md --lang zh \
  --min-chars 2000 --max-chars 4000

python -m unittest discover -s tests -p "test_*.py"
```

The checker covers word and character count, ASCII quote use in Chinese body
text, placeholder text, paragraph length, outline-shaped output, and mixed-POV
hints. It does not judge literary quality.

## Provenance and license

The rules, checklists, prompts, and code in this repository are original.
External sources were used for concepts and genre grounding; no copyrighted
text is reproduced. See `references/sources.md` for the source list.

MIT. See `LICENSE`.
