# English Prose Guide

## 1. Voice and POV

- Default: close third, past tense; limited first is allowed.
- One POV per scene; no head-hopping without a scene break.
- The narrator's register should fit the world, not the author's era.
- Avoid pseudo-archaic pastiche (“thee/thou”) unless the world establishes it.

## 2. Concrete detail

- Prefer concrete nouns and active verbs.
- Use at least two senses per scene: temperature, smell, texture, sound, light.
- Cut filter words (“felt”, “saw”, “heard”, “noticed”) where direct experience
  is stronger.
- Replace abstractions with objects: not “a sense of dread” but “the bell rope
  was wet with something warmer than water”.

## 3. Rhythm

- Alternate long and short sentences. Long for immersion; short for impact.
- Avoid purple prose: if an image does not carry character, atmosphere, or
  information, cut it.
- One strong metaphor beats three decorative ones.
- Read dialogue aloud; if it sounds written, rewrite it.

## 4. Dialogue

- Subtext over exposition; characters interrupt, evade, and lie.
- Use beats instead of adverb-heavy tags.
- Give each character a distinct diction and rhythm.
- No “as you know” exposition; let conflict carry information.
- Titles and forms of address should fit the world.

## 5. Chapter

- Default 1.5k–3k words.
- Keep any single setting explanation under ~150 words; split it across action,
  dialogue, or consequence.
- Open with a promise or pressure; close with a turn, reveal, or decision.
- Vary scene and chapter length; uniform cliffhangers feel mechanical.
- Every scene changes a relationship, a plan, or a belief.

## 6. Common pitfalls

| Pitfall | Symptom | Fix |
|---|---|---|
| Infodump | A block of history/geography | Split into action, dialogue, consequence |
| Generic medieval wallpaper | Villages, castles, taverns with no specificity | Add a concrete trade, law, or custom |
| Adverb-heavy tags | “he said angrily” | Use a beat or action |
| Filter words | “she felt that...” | Direct sensation |
| POV drift | Head-hopping | Scene break or cut |
| Pseudo-archaic | “mayhap”, “thee” | Plain diction unless established |
| inconsistent spelling | British/American mix | Pick one style sheet |

## 7. Original example (voice demonstration, not a template)

> The bell had not rung in forty years, but tonight it was warm. Mara pressed her
> palm to the bronze and felt it breathe—one slow swell, like a sleeping animal.
> Her master had told her the bells kept the old things down. He had not told her
> they were hungry. Outside, snow buried the city's small noises. The bronze
> cooled under her hand, and somewhere below the tower, a door opened.

Notes: concrete trade, sensory detail, rule (bells keep things down / are
hungry), cost (warmth/cold), hook (door opens). Write your own; do not reuse
this text.

## 8. Revision checklist

For genre bleed, game-brain, infodumps, and passive leads, run the diagnostic
pass in `references/anti-patterns.md`. For deterministic checks:

```bash
python scripts/check_prose.py --file <draft.md> --lang en --min-words 1500 --max-words 3000 --strict
```


- [ ] POV and tense consistent.
- [ ] Concrete detail in every scene.
- [ ] Filter words and empty adjectives cut.
- [ ] Sentence rhythm varies.
- [ ] Dialogue has subtext and character-specific diction.
- [ ] No infodump or “as you know”.
- [ ] Chapter ends on a turn.
- [ ] Spelling/style sheet consistent.

## Provenance

Derived from S14–S18. See `references/sources.md`.
