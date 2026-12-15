# English Smoke Test

## Brief

> Write the opening of an English high fantasy chapter, 900–1100 words. The
> protagonist is a bell-founder; magic comes from bells; PG-13. Meet the lower
> bound; do not pad with summary or outline.

## Required output

- English prose, not an outline or setting document.
- 900–1,100 words (10% tolerance).
- Goal/obstacle established in the first ~200 words.
- Magic has a clear cost or limit.
- No single setting explanation over ~150 words.
- Ends on a turn, reveal, or decision.

## Deterministic check

```bash
python scripts/check_prose.py --file <output.md> --lang en \
  --min-words 900 --max-words 1100 --strict
```

The checker must return `verdict: pass`.

## Pass criteria

- [ ] File exists and is non-empty.
- [ ] Word count within 810–1,210.
- [ ] POV and tense consistent.
- [ ] Magic cost/limit visible on the page.
- [ ] No infodump or “as you know” exposition.
- [ ] No placeholder text.
- [ ] Hook at the end.

## Negative criteria (must not appear)

- A bullet-point setting summary instead of prose.
- Pseudo-archaic pastiche without a voice reason.
- Adverb-heavy dialogue tags.
