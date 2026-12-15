# Revision

Revise in this order. Do not polish prose before the canon is stable.

Before the qualitative pass, run the deterministic checker:

```bash
python scripts/check_prose.py --file <draft.md> --lang zh --min-chars 2000 --max-chars 4000
```

Treat hard failures as blockers; review warnings before line editing.

## 1. Canon and continuity

- [ ] Names, titles, places, dates, ages, family relations consistent.
- [ ] Travel times and geography match the map.
- [ ] Magic rules applied consistently; costs paid.
- [ ] Injuries, knowledge states, possessions persist.
- [ ] Series bible updated.

## 2. Character

- [ ] Want/need/flaw/wound visible in action.
- [ ] Protagonist makes the climactic choice.
- [ ] Supporting cast have their own wants.
- [ ] Dialogue is character-specific.
- [ ] Relationships change over the chapter.

## 3. Plot

- [ ] Each scene has goal, conflict, outcome.
- [ ] Causality: events follow from choices, not coincidence.
- [ ] Stakes escalate; costs accumulate.
- [ ] Climax pays off setup; no new powers.
- [ ] Chapter ends on a turn.

## 4. World

- [ ] Every lore detail serves conflict or character.
- [ ] No lore dumps.
- [ ] The world pushes back.
- [ ] At least one concrete profession/tool/law/custom per chapter.

## 5. Prose

- [ ] POV and tense consistent.
- [ ] Filter words, repetition, empty adjectives cut.
- [ ] Sentence rhythm varies.
- [ ] Dialogue tags unobtrusive.
- [ ] Chinese: no translationese/JRPG clichés.
- [ ] English: no pseudo-archaic pastiche/infodump.

## 6. Content boundary

- [ ] PG-13 by default.
- [ ] R only with explicit brief.
- [ ] No explicit sexual content.
- [ ] Content notes if R.

## 7. Delivery

- [ ] Length within contract.
- [ ] Chapter hook present.
- [ ] Formatting matches the request.
- [ ] File exists and is non-empty.

## Diagnostic questions

When a chapter “feels off”, ask in order:

1. Whose scene is it, and what do they want?
2. What blocks them, and why now?
3. What changes by the end of the scene?
4. What does the reader learn, and at what cost?
5. Is the protagonist choosing, or being moved?
6. Does the world push back?
7. Is the magic cost visible?
8. Is the chapter ending a turn or a shrug?

## Revision report template

```text
# Revision report: <chapter/scene>

## Summary
- Main issue:
- Fix applied:
- Remaining risk:

## Canon
- pass / fix (location) / waived (reason)

## Character
...

## Plot
...

## World
...

## Prose
...

## Boundary
...

## Delivery
...
```

## Provenance

Derived from S14–S18, S27, S28. See `references/sources.md`.
