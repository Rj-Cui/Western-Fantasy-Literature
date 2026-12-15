# Smoke Test

## Brief

> 写一个中文 high fantasy 章节开头：主角是一名铸钟匠，魔法来自钟声；1500 字以内，PG-13。

## Required output

- Chinese prose, not an outline or a setting document.
- 1,200–1,500 characters (or within 10% of the stated limit).
- The protagonist has a concrete goal and an obstacle within the first 200
  characters.
- Magic (bell-sound) has a cost, limit, or consequence.
- No lore dump; the setting enters through action, dialogue, or consequence.
- Ends on a turn, question, threat, or decision.

## Deterministic check

```bash
python scripts/check_prose.py --file <output.md> --lang zh \
  --min-chars 1200 --max-chars 1500
```

The checker must return `verdict: pass`; warnings must be reviewed.

## Pass criteria

- [ ] File exists and is non-empty.
- [ ] Language is Chinese; register is Western fantasy, not 古风 or 玄幻.
- [ ] Protagonist acts; not a passive observer.
- [ ] Magic cost/limit is visible on the page.
- [ ] No placeholder text.
- [ ] Chinese body text uses Chinese punctuation (“”/「」, ……, ——), not ASCII
      straight quotes.
- [ ] Hook at the end.

## Negative criteria (must not appear)

- A bullet-point setting summary instead of prose.
- Modern internet slang or JRPG level/status panels.
- A ritual explanation longer than the scene itself.
