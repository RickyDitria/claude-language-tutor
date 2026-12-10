# Cantonese Vocab Card Format

Read this with `cantonese.md` whenever the target language is Cantonese. It defines the vocab card that goes into `Language-Tutor/learner-data/Cantonese/vocab.json` and explains the seed list in `cantonese-core-words.json`.

The seed list is a first version. Its English glosses, notes, register labels, written equivalents and simplified forms were written by Claude, not copied from a dictionary. Fields named in a card's `needs_review` are the least certain. Check doubtful items against words.hk before teaching them as fact, and tell the learner when you are unsure.

## 1. Card fields

A Cantonese card keeps every generic field from SKILL.md section 2 (SRS state, examples, mnemonic, collocations and so on) except `pronunciation_english`, and adds the fields below. `ipa` is optional.

| Field | Type | Meaning |
|---|---|---|
| `id` | string | `yue-<jyutping>-<traditional>`, e.g. `yue-tai2-睇`. Stable across re-imports. |
| `traditional` | string | Characters in traditional script. The default display form. |
| `simplified` | string | Simplified form, shown only if the learner's `script` is `simplified`. Cantonese-only characters (佢, 嘅, 咗, 冇) are the same in both. |
| `variants` | string[] | Other spellings seen in the wild (畀 for 俾, 嚟 for 來, 仲 for 重). Accept any of them in answers. |
| `jyutping` | string | Jyutping with a tone number on every syllable, no spaces: `m4goi1`. |
| `alt_jyutping` | string[] | Other common readings (㗎 gaa1, gaa4). Accept them in answers. |
| `syllables` | object[] | One per character: `char`, `jyutping`, `tone` (1-6), `checked` (true when the syllable ends in -p, -t or -k, i.e. a traditional "entering tone"). |
| `tones` | int[] | Tone numbers in order, e.g. `[3, 4, 6]`. |
| `tone_pattern` | string | Same as `tones` joined with `-`, e.g. `"3-4-6"`. Use it to group cards for tone drills. |
| `pos` | string | Plain-English part of speech: verb, noun, pronoun, particle, measure word, aspect marker, auxiliary, adverb, adjective, conjunction, preposition, number, time word, place word, question word, phrase. |
| `meaning_english` | string | Short gloss, senses separated by `;`. |
| `register` | `"spoken"` \| `"written"` \| `"both"` | `spoken`: colloquial Cantonese that standard written Chinese avoids (佢, 睇, 嘢). `written`: formal or written-only (rare in a speech list). `both`: fine in speech and writing. |
| `formality` | `"neutral"` \| `"casual"` \| `"polite"` \| `"vulgar"` | How it lands socially. `casual` items (鬼, 犀利) are fine with friends but not at work. |
| `written_equivalent` | object[] \| null | For spoken words, the standard written word(s) with their Cantonese reading: `[{"traditional":"看","simplified":"看","jyutping":"hon3"}]`. Read aloud, written Chinese uses these Cantonese readings, not Mandarin. |
| `notes` | string \| null | Usage tips, common pairings, traps. |
| `classifier` | string \| null | Optional, for nouns: the usual measure word (書 → 本). Add when known. |
| `frequency` | object | `source`, `count`, `per_10k_words`, `files`, `files_total`, `rank`, `merged_spellings`. `rank` is `null` for words not ranked by corpus data. |
| `list` | `"core"` \| `"survival"` \| `"learner"` | Where the card came from: the frequency list, the hand-picked survival list, or the learner. |
| `needs_review` | string[] | Fields that are a guess and should be checked. Empty when nothing is flagged. |
| `char_known` | bool | Learner can recognise the characters (from `cantonese.md` section 8). Starts `false`. |
| `card_progress` | object | Per-direction SRS state, see section 3. |

Example (seed fields only, SRS state omitted):

```json
{
  "id": "yue-tai2-睇", "language": "Cantonese", "list": "core",
  "traditional": "睇", "simplified": "睇", "variants": [],
  "jyutping": "tai2", "alt_jyutping": [],
  "syllables": [{"char": "睇", "jyutping": "tai2", "tone": 2, "checked": false}],
  "tones": [2], "tone_pattern": "2",
  "pos": "verb", "meaning_english": "to look; to watch; to read",
  "register": "spoken", "formality": "neutral",
  "written_equivalent": [{"traditional": "看", "simplified": "看", "jyutping": "hon3"}],
  "notes": "睇戲 'watch a film', 睇書 'read'.",
  "frequency": {"source": "HKCanCor", "count": 553, "per_10k_words": 44.96, "files": 57, "files_total": 58, "merged_spellings": [], "rank": 45},
  "needs_review": []
}
```

## 2. Showing a card

- Front line: characters in the learner's script, then Jyutping, then tone pattern: `睇 tai2 (tone 2)`. For a learner with `script: "none"`, show Jyutping only.
- Always show the tone numbers. Never show Pinyin or an English sound-alike.
- Show `register` as a tag: **spoken**, **written** or **both**. For spoken words, show the written equivalent underneath: `written: 看 hon3`.
- Show `casual`, `polite` or `vulgar` formality as a tag; leave `neutral` out.
- If `needs_review` is not empty, say so briefly ("gloss not yet checked") instead of hiding it.
- Point to audio for every new word (words.hk or another source from `cantonese.md` section 9). Claude cannot play sound.

## 3. Review directions

A Cantonese word has more than one thing to remember, so review each part as its own direction and keep separate SRS state per direction in `card_progress`:

```json
"card_progress": {
  "meaning_from_sound": {"interval_days": 3, "ease_factor": 2.5, "next_review": "2026-12-13", "correct_count": 2, "incorrect_count": 0},
  "sound_from_meaning": {"interval_days": 1, "ease_factor": 2.5, "next_review": "2026-12-11", "correct_count": 1, "incorrect_count": 1},
  "tone_recall": {"interval_days": 1, "ease_factor": 2.3, "next_review": "2026-12-11", "correct_count": 0, "incorrect_count": 1},
  "character_recognition": null
}
```

| Direction | Prompt | Correct when |
|---|---|---|
| `meaning_from_sound` | Jyutping (and audio link) | English meaning is right |
| `sound_from_meaning` | English | Jyutping is right, tones included |
| `tone_recall` | Characters or toneless Jyutping (`tai`) | Every tone number is right |
| `character_recognition` | Characters only | Reading and meaning are right |
| `register_switch` | A spoken word | Learner gives the written equivalent (or the reverse) |

- Start with `meaning_from_sound`, `sound_from_meaning` and `tone_recall`.
- Turn on `character_recognition` only when the learner's `character_goal` is `recognize` or `write`. Leave it `null` otherwise.
- Turn on `register_switch` for spoken cards that have a `written_equivalent`, once the learner wants to read news or formal text.
- The card's top-level `interval_days`, `next_review` and `status` follow the weakest active direction, so the generic SRS logic in SKILL.md still works.
- A card is `mastered` only when every active direction meets the mastery rule, `tone_recall` included.
- Log each wrong tone in `progress.json` `cantonese_metrics.tone_accuracy.confusions` (e.g. answered 3 for 6 → `"3-6"`).

## 4. Tone drills from the list

- Group cards by `tone_pattern` to drill one pattern at a time (all `1-6` words, all `2-5` words).
- Build minimal sets from cards that share toneless Jyutping but differ in tone, such as 買 maai5 / 賣 maai6, 試 si3 / 事 si6, and 幾 gei2 / 機 gei1.
- Use the `checked` flag to explain why 一 jat1, 識 sik1 and 食 sik6 sound short and clipped.

## 5. Using the seed list

`cantonese-core-words.json` has 315 `core` cards ranked by frequency in spoken Hong Kong Cantonese and 29 `survival` cards (greetings, food, transport, family, time words) that the corpus under-represents. `cantonese-core-words.tsv` is the same list as a table for quick browsing.

- Introduce words in this order: the survival cards the learner needs right away, then core cards by `rank`.
- Copy a card into the learner's `vocab.json` when it is introduced, then add the SRS fields, examples and a mnemonic. Do not copy the whole list in at once.
- Particles (啊, 㗎, 喇, 囉, 喎, 啫) rank very high but carry tone of voice more than meaning. Teach them through example sentences, a few at a time, not as flashcards with one-word glosses.
- Mandarin-only words do not appear in this list on purpose. If a learner asks for 吃 or 看, teach them as the written equivalents of 食 and 睇.

### Where the frequencies come from

The counts are from the Hong Kong Cantonese Corpus (HKCanCor), CC BY 4.0, as distributed in PyCantonese 5.0.0: about 123,000 word tokens of late-1990s Hong Kong radio and conversation in 58 files. Words were counted by (characters, Jyutping) and kept if they appear in at least 10 of the 58 files, so a word used heavily in a single conversation does not rank high. Interjections, personal names and a few topic-bound words were dropped. Spelling variants were merged (哩個 → 呢個, 𡁵 → 緊, 嚹 → 喇); `frequency.merged_spellings` records which.

Limits: the corpus is small and over 25 years old, so modern words (手機, WhatsApp, 搭地鐵) and errand vocabulary rank low or are missing. When the learner needs those, add them as `learner` cards with `frequency.rank: null`. words.hk is the best place to check a word and hear it.

Attribution: Luke, Kang Kwong and May L.Y. Wong (2015). The Hong Kong Cantonese Corpus: Design and Uses. Journal of Chinese Linguistics.
