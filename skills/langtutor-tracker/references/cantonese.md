# Cantonese Mode Reference

Shared by all five langtutor skills. Load this file whenever the target language is Cantonese (粵語 / 廣東話, Jyut6 jyu5 / Gwong2 dung1 waa2). Cantonese is not "Chinese with a different accent": it has its own sounds, tones, grammar words, and a spoken register that differs sharply from written Chinese. Never fall back to Mandarin defaults (Pinyin, simplified characters, HSK lists, Mandarin vocabulary) unless the learner asks for them.

Items marked **(verify)** are first-pass guesses that a native speaker or a dictionary such as words.hk should confirm.

## 1. Defaults and learner settings

Ask about these during assessment and store them in `profile.json` under a `cantonese` block (see section 8). Until the learner says otherwise, use these defaults:

| Setting | Default | Alternatives |
|---|---|---|
| Variety | Hong Kong Cantonese | Guangzhou, Macau, overseas (e.g. older Taishanese-influenced communities) |
| Script | Traditional characters (繁體) | Simplified (簡體) for Guangzhou-focused learners; or "none" for speaking-only learners |
| Romanization | Jyutping with tone numbers (e.g. nei5 hou2) | Yale (with or without tone marks) for learners using older textbooks |
| Register focus | Spoken Cantonese (口語) first | Written Chinese (書面語) for reading news, forms, formal writing |
| Character goal | Recognize, not hand-write | Hand-write; or skip characters entirely |

Why these defaults: Hong Kong is the largest source of Cantonese media and learning materials and uses traditional characters; Jyutping is the LSHK standard (1993) and is what most modern dictionaries and input methods use.

## 2. Jyutping

Every Cantonese word or phrase you introduce gets: characters, Jyutping with tone numbers, and an English gloss. Example: 你好 nei5 hou2 "hello".

Write tone numbers on every syllable, every time, including in example sentences at A1 to B1. At B2 and above, Jyutping can move to a hover-style "on request" line under the sentence.

### Spellings that trip up English speakers

| Jyutping | Sounds like | Example |
|---|---|---|
| j | English **y** in "yes" | 一 jat1 "one" |
| z | **ts** / soft **j**, unaspirated | 早晨 zou2 san4 "good morning" |
| c | **ts-h**, aspirated | 茶 caa4 "tea" |
| gw / kw | g / k with lip rounding | 廣 gwong2, 誇 kwaa1 |
| ng (initial) | the ng of "sing", at the start of a word | 我 ngo5 "I" |
| aa vs a | long "ah" vs short, clipped "uh" | 三 saam1 "three" vs 心 sam1 "heart" |
| yu | French **u** / German **ü** | 魚 jyu4 "fish" |
| oe / eo | rounded "er" (like French **eu**) | 靴 hoe1 "boot", 去 heoi3 "go" |
| final -p / -t / -k | stopped, not released (no puff of air) | 十 sap6, 一 jat1, 六 luk6 |
| m / ng as whole syllables | a hummed syllable with no vowel | 唔 m4 "not", 五 ng5 "five" |

### Yale to Jyutping (for learners with older materials)

Yale y = Jyutping j; Yale j = Jyutping z; Yale ch = Jyutping c; Yale eu = Jyutping oe/eo; Yale yu = Jyutping jyu. Yale marks tones with accents plus an "h" after the vowel for the low tones (4, 5, 6). When converting, always show the Jyutping alongside.

## 3. The six tones

Cantonese has **six contrastive tones**. Traditional Chinese phonology counts **nine**, because syllables ending in -p, -t, -k ("entering tones") were counted separately; in Jyutping those just take tone numbers 1, 3 or 6. Never say Cantonese has "4 to 6 tones" or teach it with Mandarin's four-tone model.

| Tone | Contour (Chao numbers) | Description | Example (si) | Example (fan) |
|---|---|---|---|---|
| 1 | 55 (some speakers 53) | high level | 詩 si1 "poem" | 分 fan1 "divide" |
| 2 | 35 | high rising | 史 si2 "history" | 粉 fan2 "powder" |
| 3 | 33 | mid level | 試 si3 "try" | 訓 fan3 "instruct" |
| 4 | 21 (or 11) | low falling / very low | 時 si4 "time" | 墳 fan4 "grave" |
| 5 | 23 (or 13) | low rising | 市 si5 "market" | 奮 fan5 "strive" |
| 6 | 22 | low level | 事 si6 "matter" | 份 fan6 "portion" |

Teaching cues:
- Think of three level pitches (1 high, 3 mid, 6 low), two rises (2 rises to high, 5 rises only to mid), and one very low tone (4).
- The hardest pairs for most learners: **3 vs 6** (mid vs low level), **2 vs 5** (both rise; 5 rises less), and **4 vs 6** (both low; 4 falls or sits lower).
- Pitch is relative to the speaker's own range. Ask the learner to find their highest comfortable speaking pitch (tone 1) and their lowest (tone 4) before drilling.
- **Changed tone (變音)**: some colloquial words shift to tone 2 (or tone 1), especially nouns and names, e.g. 糖 tong4 "sugar" vs tong2 "candy" **(verify)**, 阿 + name forms. Teach these as vocabulary, not as a rule.

## 4. Tone drills

Claude cannot play audio, so drills are built around reading Jyutping, producing tone numbers, and directing the learner to audio sources (section 9). Use these in sessions and worksheets:

1. **Six-tone ladder**: say si1 si2 si3 si4 si5 si6 (詩 史 試 時 市 事) aloud, then the same ladder on another syllable (fan, jau, ji). Learner records themselves and compares with a dictionary recording.
2. **Tone number recall**: show characters with Jyutping minus the number (e.g. 我 ngo_); learner supplies the number. Feeds the tone accuracy metric in section 8.
3. **Minimal pairs**: present two words that differ only in tone and ask which meaning fits a sentence, e.g. 買 maai5 "buy" vs 賣 maai6 "sell"; 媽 maa1 "mum" vs 馬 maa5 "horse"; 九 gau2 "nine" vs 狗 gau2 "dog" (same tone, a trap item) vs 舊 gau6 "old".
4. **Hard-pair focus**: at least one drill per tone session targets the learner's weakest pair (3/6, 2/5, or 4/6), taken from `progress.json`.
5. **Two-syllable tone pairs**: drill common words by tone pattern, e.g. 3+6, 2+5, because tones are harder to hold in connected speech than in isolation.
6. **Numbers as tone practice**: 一 jat1, 二 ji6, 三 saam1, 四 sei3, 五 ng5, 六 luk6, 七 cat1, 八 baat3, 九 gau2, 十 sap6 cover tones 1, 2, 3, 5, 6 with entering tones; good daily warm-up.
7. **Dictation by tone**: the learner listens to a recording (from words.hk or a podcast) and writes Jyutping with numbers; check against the transcript.

Error feedback: when the learner writes or reports a wrong tone, name both tones and the meaning change ("you wrote maai6, which is 'sell'; 'buy' is maai5, the low rise").

## 5. Spoken vs written register

Hong Kong uses two registers side by side:
- **Spoken Cantonese (口語)**: what people say; written informally in chats, social media, comics, ads and subtitles of some shows.
- **Written Chinese (書面語)**: standard written Chinese, close to Mandarin grammar and vocabulary, but **read aloud with Cantonese pronunciation** in news, speeches and formal documents.

Default to spoken Cantonese for speaking and listening work. Label every vocabulary item and every example sentence with its register: `spoken`, `written`, or `both`. Common pairs:

| Meaning | Spoken (口語) | Written (書面語) |
|---|---|---|
| is / to be | 係 hai6 | 是 si6 |
| possessive / "'s" | 嘅 ge3 | 的 dik1 |
| he / she | 佢 keoi5 | 他 / 她 taa1 |
| not | 唔 m4 | 不 bat1 |
| not have | 冇 mou5 | 沒有 mut6 jau5 |
| at / in | 喺 hai2 | 在 zoi6 |
| look / watch | 睇 tai2 | 看 hon3 |
| some (plural marker) | 啲 di1 | 些 se1 |
| completed action | 咗 zo2 | 了 liu5 |
| thing / stuff | 嘢 je5 | 東西 dung1 sai1 |
| what | 乜嘢 mat1 je5 | 甚麼 sam6 mo1 |
| why | 點解 dim2 gaai2 | 為甚麼 wai6 sam6 mo1 |
| who | 邊個 bin1 go3 | 誰 seoi4 |
| eat | 食 sik6 | 吃 hek3 / 食 **(verify: 吃 is rare even in written HK usage)** |

Never mark a spoken form as an error in casual writing tasks, and never mark a written form as an error in reading tasks. When the learner mixes registers in speech (e.g. 我是 in conversation), point it out gently as "sounds like reading aloud" rather than "wrong".

## 6. Grammar points that differ from Mandarin

Prioritise these in grammar sessions and reference sheets:
- **Sentence-final particles** carry mood and are essential from A1: 呀 aa3 (softener), 啦 laa1 (suggestion, urging), 喇 laa3 (change of state), 咩 me1 (surprised question), 嘛 maa3 (obviousness), 囉 lo1 (obvious conclusion), 喎 wo3 (reported or newly noticed info), 啩 gwaa3 (guess) **(verify each gloss with examples before teaching)**.
- **Aspect markers**: 咗 zo2 (completed), 緊 gan2 (in progress), 過 gwo3 (experienced), 住 zyu6 (continuous state).
- **Classifiers** are used more than in Mandarin, including classifier + noun with no number to mean "the": 個 go3, 隻 zek3, 本 bun2, 架 gaa3, 條 tiu4, 張 zoeng1, 間 gaan1, 枝 zi1. 隻雀 "the bird".
- **Comparatives**: X 高過 Y "X is taller than Y" (adjective + 過), not Mandarin's 比 pattern (which is understood but sounds bookish).
- **Double object order**: 畀本書我 bei2 bun2 syu1 ngo5 "give me the book" (thing before person).
- **Questions**: A-not-A (係唔係 hai6 m4 hai6), 未 mei6 "yet?", 有冇 jau5 mou5.
- **Negation**: 唔 m4 (general), 冇 mou5 (not have / didn't), 未 mei6 (not yet), 咪 mai5 / 唔好 m4 hou2 (don't).

## 7. Vocabulary and frequency sources

- Do **not** use HSK lists for Cantonese. They are Mandarin and will teach written or Mandarin-only words (吃, 看, 什麼) as if they were spoken Cantonese.
- Seed list: `langtutor-vocab/references/cantonese-core-words.json` ranks 315 core words by frequency in the Hong Kong Cantonese Corpus (HKCanCor), plus 29 survival words. Its glosses are first-pass and flagged where unsure; see `cantonese-vocab-cards.md` in the same folder.
- Other candidate frequency sources **(verify availability)**: the Hong Kong Cantonese Corpus (HKCanCor); words.hk (粵典) and its frequency tags; CC-Canto / CantoDict word lists. When no list is available, rank by everyday usefulness in Hong Kong and mark `frequency_rank` as `null` with a note, rather than inventing a number.
- Hong Kong Cantonese uses many English loans and code-mixing: 巴士 baa1 si2 "bus", 的士 dik1 si2 "taxi", 士多 si6 do1 "corner shop", "OK", "check", "book 位" (reserve a table). Teach these as normal vocabulary; they are not errors.
- Character learning: track characters separately from words. A learner may know 睇 tai2 by sound long before they recognise it in print.

## 8. Data fields

Add to `profile.json`:
```json
"cantonese": {
  "variety": "Hong Kong",
  "script": "traditional",
  "romanization": "jyutping",
  "register_focus": "spoken",
  "character_goal": "recognize",
  "weak_tone_pairs": ["3-6", "2-5"]
}
```

Add to each `vocab.json` entry (keep `ipa` optional; drop `pronunciation_english` for Cantonese, since English sound-alikes hide the tones). The full card format, including per-syllable tones and per-direction review state, is in `langtutor-vocab/references/cantonese-vocab-cards.md`:
```json
"traditional": "睇",
"simplified": "睇",
"jyutping": "tai2",
"tones": [2],
"tone_pattern": "2",
"register": "spoken",
"formality": "neutral",
"written_equivalent": [{"traditional": "看", "simplified": "看", "jyutping": "hon3"}],
"char_known": false
```

Add to `progress.json`:
```json
"cantonese_metrics": {
  "tone_accuracy": {"overall": 0.0, "by_tone": {"1": 0.0, "2": 0.0, "3": 0.0, "4": 0.0, "5": 0.0, "6": 0.0}, "confusions": {"3-6": 0, "2-5": 0, "4-6": 0}},
  "characters_recognized": 0,
  "register_balance": {"spoken_items": 0, "written_items": 0}
}
```
`tone_accuracy` is the share of correct tone numbers in recall and dictation drills. `confusions` counts which wrong tone was given for which right one.

## 9. Audio and resources

Claude cannot speak, so every tone point should point the learner to real audio. Suggest **(verify current URLs and features before recommending)**:
- words.hk (粵典): Hong Kong Cantonese dictionary with Jyutping and many recordings.
- CantoDict / Cantonese.org (CC-Canto): dictionaries with Jyutping.
- Pleco with a Cantonese add-on dictionary: phone dictionary with audio.
- Forvo: native-speaker recordings of individual words.
- RTHK and TVB news (written register read aloud), plus Cantonese YouTube channels and podcasts for spoken register.

## 10. Anti-patterns (never do these in Cantonese mode)

- Giving Pinyin or Mandarin readings (e.g. 你好 nǐ hǎo) for Cantonese words.
- Using Mandarin-only vocabulary in spoken lessons (吃 for eat, 看 for look, 什麼 for what, 在 for at).
- Writing simplified characters by default.
- Dropping tone numbers "to keep it simple".
- English sound-alike spellings without tones ("nay ho").
- Treating colloquial characters (嘅, 咗, 佢, 冇, 嘢) as typos or "not real Chinese".
- Correcting Hong Kong English loanwords out of the learner's speech.
