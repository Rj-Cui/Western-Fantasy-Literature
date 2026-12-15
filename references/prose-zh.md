# Chinese Prose Guide

## 1. Register

Western-fantasy Chinese prose = concrete medieval or secondary-world detail +
restrained lyricism + readable modern Chinese.

- Use period vocabulary as seasoning only: forms of address, objects, rituals,
  oaths. Do not write whole paragraphs in classical Chinese.
- Avoid two extremes:
  - **Over-translated prose**: long attributives, passive sentences, stacked
    abstract nouns, a possessive particle in every sentence.
  - **Over-web-novel prose**: modern memes, internet slang, game-panel tone.
- The narrator may have warmth, but must not steal the scene.

## 2. Less is more

Every descriptive passage must serve at least one function:

- character;
- psychological state;
- atmosphere or danger;
- necessary information;
- plot movement.

If it serves none of these, cut it. A few precise images beat an exhaustive
inventory.

## 3. Sentences and imagery

- Alternate long and short sentences: long to unfold, short to land the blow.
- Prefer concrete nouns: bell, iron, salt, snow, candle wax, horse sweat, wet
  wool.
- Avoid stacked adjectives; one precise verb is worth three adjectives.
- Draw metaphors from the story's world: bell tones, anvils, frost, crows,
  prayers. Do not use modern technology as the comparison.
- Use at least two senses: temperature, smell, texture, sound, light.
- Chinese punctuation: use “ ” or 「 」 for quotation marks, …… for ellipsis,
  and —— for the dash. **ASCII straight double quotes are a hard failure**;
  replace each one with Chinese quotation marks before output.

## 4. Dialogue

- Make speech reflect identity: a knight, mage, merchant, farmer, noble, and
  thief use different vocabulary and rhythm.
- Keep forms of address, honorifics, oaths, and catchphrases consistent.
- Dialogue should carry conflict, not serve as a manual.
- Allow silence, interruption, and non-answers; subtext is stronger than
  explanation.
- Avoid modern particles and slang (“ok”, “绝了”, “破防”) unless the character
  calls for them.

## 5. Chapters

- Default length: 2,000–4,000 characters.
- Within the first 200 characters, establish a concrete goal or obstacle. If
  the first paragraph is atmosphere, move the goal or obstacle into the first
  two sentences.
- End on a hook: a turn, question, threat, or decision.
- Split setting into action, dialogue, and consequence; do not dump a block of
  lore.
- A single explanatory setting paragraph should not exceed about 200
  characters. Longer passages must be split into action, dialogue, or
  consequence.
- Every chapter needs at least one concrete detail: a tool, a law, a food, a
  sound.

## 6. Common problems

| Problem | Symptoms | Fix |
|---|---|---|
| Translationese | Long attributives, passive sentences, stacked possessive particles | Split sentences; switch to active voice; cut abstract nouns |
| JRPG-style fantasy | Hero/demon lord/level screen/cooking duel | Replace with local institutions, trades, politics |
| Lore dump | Long blocks of history or geography | Break into conflict and consequence |
| Power inflation | New ability every chapter | Deepen existing rules; give abilities costs |
| Exposition characters | Characters exist only to explain | Give each a private want; add subtext to dialogue |
| Hollow ornament | Rich imagery with no function | For each paragraph ask what it does |

## 7. Original example (Chinese; voice demonstration only, not a template)

> 铸钟匠把最后一枚铜钉敲进钟腹时，整座塔都轻轻震了一下。他听见钟里有什么东西翻身，像一只被吵醒的鸟。师傅说过，钟声能镇住不该醒的东西；师傅没说过，钟也会饿。窗外，雪把城里的哭声压得很低。他伸手去摸钟唇，指尖立刻结了一层薄霜——这一次，钟要的不是铜。

English rendering: When the bell-founder drove the last copper nail into the
bell's belly, the whole tower trembled once. He heard something turn over
inside the bell, like a bird woken from sleep. His master had said the bell's
voice could hold down things that should not wake; his master had not said the
bell could hunger. Outside the window, snow pressed the city's weeping low. He
reached for the bell's lip, and a thin frost formed under his fingertips at
once—this time, the bell did not want copper.

Key points: a concrete trade, sensory detail, rules (bell sound binds things /
the bell hungers), a cost (frost / not copper), and a closing hook.

## 8. Revision checklist

For genre bleed, game-brain, lore dumps, and passive leads, run the diagnostic
pass in `references/anti-patterns.md`. For deterministic checks:

```bash
python scripts/check_prose.py --file <draft.md> --lang zh --min-chars 2000 --max-chars 4000
```

- [ ] Every descriptive passage has a function.
- [ ] No long translationese sentences.
- [ ] No modern internet slang or JRPG stock terms.
- [ ] Dialogue carries identity and subtext.
- [ ] Setting appears through action and consequence.
- [ ] The chapter ends on a hook.
- [ ] The length is within the contract.

## Provenance

Derived from S25, S26, S27, S28. See `references/sources.md`.
