# Emotion Wheel → Lesson Search: Test Results

**Config:** E5 top-10 retrieval → CE rerank top-5

**Models:** `intfloat/e5-small-v2` (retrieval) + `cross-encoder/ms-marco-MiniLM-L-6-v2` (rerank)

**Corpus:** 77 lesson texts

---

## Category Summary

| Category | Avg Top Cosine | Avg Top CE | Min CE | Max CE | Count |
|----------|---------------|-----------|--------|--------|-------|
| Sad | 0.8297 | -8.4010 | -9.8348 | -7.2080 | 12 |
| Mad | 0.8480 | -9.1858 | -10.3628 | -7.3561 | 12 |
| Scared | 0.8226 | -8.8305 | -10.3341 | -4.2786 | 12 |
| Joyful | 0.8131 | -5.8914 | -8.8940 | -2.9495 | 12 |
| Powerful | 0.8197 | -8.4691 | -9.4167 | -7.4193 | 12 |
| Peaceful | 0.8314 | -7.4920 | -8.6861 | -4.6607 | 12 |

---

## Per-Emotion Results

### SAD

#### Sad > Lonely > Isolated
**Query:** `I feel Sad because I feel Lonely, because I feel Isolated`

**Top cosine:** 0.8204  |  **Top CE:** -8.3784

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.3784 | 0.7975 | Bring the wandering mind back gently, little by little, without despair. | 2:66-66, 2:66-69 |
| 2 | -9.6815 | 0.8204 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 3 | -9.8608 | 0.7921 | Name the state driving you — clarity, restlessness, or dullness. | 18:53-53, 18:53-56 |
| 4 | -9.8678 | 0.8090 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 5 | -10.3208 | 0.8025 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |

#### Sad > Lonely > Abandoned
**Query:** `I feel Sad because I feel Lonely, because I feel Abandoned`

**Top cosine:** 0.8236  |  **Top CE:** -7.2377

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.2377 | 0.8064 | Bring the wandering mind back gently, little by little, without despair. | 2:66-66, 2:66-69 |
| 2 | -9.0726 | 0.8236 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 3 | -9.4456 | 0.8167 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 4 | -9.5059 | 0.7936 | Name the state driving you — clarity, restlessness, or dullness. | 18:53-53, 18:53-56 |
| 5 | -10.0015 | 0.8044 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |

#### Sad > Vulnerable > Fragile
**Query:** `I feel Sad because I feel Vulnerable, because I feel Fragile`

**Top cosine:** 0.8336  |  **Top CE:** -8.8519

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.8519 | 0.8056 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -9.5581 | 0.8048 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 3 | -9.8412 | 0.8336 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 4 | -10.0285 | 0.7987 | Name the state driving you — clarity, restlessness, or dullness. | 18:53-53, 18:53-56 |
| 5 | -10.0554 | 0.8316 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Sad > Vulnerable > Victimized
**Query:** `I feel Sad because I feel Vulnerable, because I feel Victimized`

**Top cosine:** 0.8375  |  **Top CE:** -9.33

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.3300 | 0.7916 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -9.4413 | 0.8106 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 3 | -9.7229 | 0.8375 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 4 | -10.0430 | 0.7976 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 5 | -10.5169 | 0.8131 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Sad > Despair > Powerless
**Query:** `I feel Sad because I feel Despair, because I feel Powerless`

**Top cosine:** 0.8352  |  **Top CE:** -8.6712

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.6712 | 0.8169 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 2 | -8.9594 | 0.7952 | Let your considered values outrank your mood and impulses. | 12:15-15 |
| 3 | -9.2738 | 0.8352 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 4 | -9.8432 | 0.8173 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 5 | -9.8847 | 0.8127 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

#### Sad > Despair > Grief
**Query:** `I feel Sad because I feel Despair, because I feel Grief`

**Top cosine:** 0.8373  |  **Top CE:** -7.2808

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.2808 | 0.8008 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 2 | -8.9670 | 0.8373 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 3 | -9.3945 | 0.8109 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 4 | -9.4022 | 0.8154 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 5 | -9.6459 | 0.8190 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Sad > Guilty > Remorse
**Query:** `I feel Sad because I feel Guilty, because I feel Remorse`

**Top cosine:** 0.8309  |  **Top CE:** -8.51

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.5100 | 0.8020 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 2 | -9.0930 | 0.8309 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 3 | -9.1620 | 0.8112 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 4 | -9.9197 | 0.8020 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 5 | -9.9725 | 0.8022 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Sad > Guilty > Ashamed
**Query:** `I feel Sad because I feel Guilty, because I feel Ashamed`

**Top cosine:** 0.8233  |  **Top CE:** -9.3716

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.3716 | 0.8156 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 2 | -9.5101 | 0.8233 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 3 | -10.0635 | 0.8112 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 4 | -10.1129 | 0.8029 | When doubt nags, resolve it by learning — then get up and act. | 2:59-59 |
| 5 | -10.1687 | 0.8040 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Sad > Depressed > Empty
**Query:** `I feel Sad because I feel Depressed, because I feel Empty`

**Top cosine:** 0.8263  |  **Top CE:** -8.4994

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.4994 | 0.8189 | Bring the wandering mind back gently, little by little, without despair. | 2:66-66, 2:66-69 |
| 2 | -8.9564 | 0.8263 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 3 | -9.5472 | 0.8107 | Name the state driving you — clarity, restlessness, or dullness. | 18:53-53, 18:53-56 |
| 4 | -9.7321 | 0.8156 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 5 | -9.7723 | 0.8089 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |

#### Sad > Depressed > Inferior
**Query:** `I feel Sad because I feel Depressed, because I feel Inferior`

**Top cosine:** 0.8255  |  **Top CE:** -9.8348

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.8348 | 0.8208 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 2 | -10.2173 | 0.8255 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 3 | -10.2663 | 0.8104 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 4 | -10.4867 | 0.8028 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 5 | -10.5350 | 0.8042 | When doubt nags, resolve it by learning — then get up and act. | 2:59-59 |

#### Sad > Hurt > Let down
**Query:** `I feel Sad because I feel Hurt, because I feel Let down`

**Top cosine:** 0.829  |  **Top CE:** -7.6378

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.6378 | 0.8060 | Let your considered values outrank your mood and impulses. | 12:15-15 |
| 2 | -9.4341 | 0.8071 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 3 | -9.6523 | 0.8290 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 4 | -9.6652 | 0.7984 | Bring the wandering mind back gently, little by little, without despair. | 2:66-66, 2:66-69 |
| 5 | -10.0733 | 0.8187 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

#### Sad > Hurt > Agonized
**Query:** `I feel Sad because I feel Hurt, because I feel Agonized`

**Top cosine:** 0.8337  |  **Top CE:** -7.208

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.2080 | 0.8149 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 2 | -10.1874 | 0.8337 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 3 | -10.3397 | 0.8086 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 4 | -10.4922 | 0.8112 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 5 | -10.5440 | 0.8028 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

### MAD

#### Mad > Critical > Skeptical
**Query:** `I feel Mad because I feel Critical, because I feel Skeptical`

**Top cosine:** 0.8146  |  **Top CE:** -8.3375

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.3375 | 0.8121 | When doubt nags, resolve it by learning — then get up and act. | 2:59-59 |
| 2 | -10.5118 | 0.8128 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 3 | -10.7900 | 0.7923 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 4 | -10.9044 | 0.8146 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 5 | -10.9183 | 0.7958 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

#### Mad > Critical > Judging
**Query:** `I feel Mad because I feel Critical, because I feel Judging`

**Top cosine:** 0.836  |  **Top CE:** -9.9983

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.9983 | 0.8360 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 2 | -10.1252 | 0.8020 | When doubt nags, resolve it by learning — then get up and act. | 2:59-59 |
| 3 | -10.4543 | 0.8049 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 4 | -10.7111 | 0.8052 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 5 | -10.8206 | 0.7988 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

#### Mad > Distant > Withdrawn
**Query:** `I feel Mad because I feel Distant, because I feel Withdrawn`

**Top cosine:** 0.8586  |  **Top CE:** -9.9656

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.9656 | 0.8586 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 2 | -10.4799 | 0.8270 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 3 | -10.5733 | 0.8159 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 4 | -10.5824 | 0.8032 | Name the state driving you — clarity, restlessness, or dullness. | 18:53-53, 18:53-56 |
| 5 | -10.7010 | 0.8228 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Mad > Distant > Numb
**Query:** `I feel Mad because I feel Distant, because I feel Numb`

**Top cosine:** 0.8563  |  **Top CE:** -10.3129

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -10.3129 | 0.8563 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 2 | -10.4196 | 0.8293 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 3 | -10.4305 | 0.8164 | Name the state driving you — clarity, restlessness, or dullness. | 18:53-53, 18:53-56 |
| 4 | -10.7496 | 0.8138 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 5 | -10.8367 | 0.8181 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |

#### Mad > Frustrated > Annoyed
**Query:** `I feel Mad because I feel Frustrated, because I feel Annoyed`

**Top cosine:** 0.8435  |  **Top CE:** -9.3896

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.3896 | 0.8435 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 2 | -9.7099 | 0.8190 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 3 | -9.9248 | 0.8013 | Name the state driving you — clarity, restlessness, or dullness. | 18:53-53, 18:53-56 |
| 4 | -10.2034 | 0.8228 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 5 | -10.4671 | 0.8046 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

#### Mad > Frustrated > Bitter
**Query:** `I feel Mad because I feel Frustrated, because I feel Bitter`

**Top cosine:** 0.8595  |  **Top CE:** -10.3628

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -10.3628 | 0.8308 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 2 | -10.3978 | 0.8595 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 3 | -10.6965 | 0.8213 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 4 | -10.7012 | 0.7958 | Name the state driving you — clarity, restlessness, or dullness. | 18:53-53, 18:53-56 |
| 5 | -10.7625 | 0.8184 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

#### Mad > Aggressive > Hostile
**Query:** `I feel Mad because I feel Aggressive, because I feel Hostile`

**Top cosine:** 0.8517  |  **Top CE:** -9.2715

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.2715 | 0.8517 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 2 | -9.2858 | 0.7994 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 3 | -9.4763 | 0.8232 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 4 | -10.0479 | 0.8230 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 5 | -10.1315 | 0.8001 | Name the state driving you — clarity, restlessness, or dullness. | 18:53-53, 18:53-56 |

#### Mad > Aggressive > Furious
**Query:** `I feel Mad because I feel Aggressive, because I feel Furious`

**Top cosine:** 0.8482  |  **Top CE:** -9.4571

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.4571 | 0.8482 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 2 | -9.6733 | 0.8101 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 3 | -9.6976 | 0.7923 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 4 | -9.7446 | 0.8214 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 5 | -9.8151 | 0.7928 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |

#### Mad > Hateful > Rage
**Query:** `I feel Mad because I feel Hateful, because I feel Rage`

**Top cosine:** 0.8555  |  **Top CE:** -8.0493

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.0493 | 0.7933 | Learn to hold the surge of desire or anger without acting on it. | 2:63-63 |
| 2 | -8.6470 | 0.8225 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 3 | -8.6962 | 0.8555 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 4 | -9.6916 | 0.8001 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 5 | -10.3938 | 0.8299 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Mad > Hateful > Violated
**Query:** `I feel Mad because I feel Hateful, because I feel Violated`

**Top cosine:** 0.8616  |  **Top CE:** -9.4425

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.4425 | 0.8616 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 2 | -9.4596 | 0.8308 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 3 | -9.9532 | 0.7919 | Do not perform restraint outwardly while feasting on it in your mind. | 2:48-48 |
| 4 | -10.6762 | 0.8186 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 5 | -10.7842 | 0.8001 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

#### Mad > Hurt > Jealous
**Query:** `I feel Mad because I feel Hurt, because I feel Jealous`

**Top cosine:** 0.8375  |  **Top CE:** -7.3561

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.3561 | 0.7976 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 2 | -9.9415 | 0.8282 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 3 | -10.2409 | 0.8375 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 4 | -10.3552 | 0.8183 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 5 | -10.4451 | 0.8129 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

#### Mad > Hurt > Bashful
**Query:** `I feel Mad because I feel Hurt, because I feel Bashful`

**Top cosine:** 0.8529  |  **Top CE:** -8.2867

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.2867 | 0.8035 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 2 | -10.2808 | 0.8529 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 3 | -10.3295 | 0.8217 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 4 | -10.4677 | 0.8248 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 5 | -10.9013 | 0.7980 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

### SCARED

#### Scared > Anxious > Worried
**Query:** `I feel Scared because I feel Anxious, because I feel Worried`

**Top cosine:** 0.8297  |  **Top CE:** -7.0959

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.0959 | 0.8016 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -8.8036 | 0.8244 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 3 | -9.5004 | 0.8297 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 4 | -9.5889 | 0.8018 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 5 | -9.6672 | 0.8008 | When doubt nags, resolve it by learning — then get up and act. | 2:59-59 |

#### Scared > Anxious > Afraid
**Query:** `I feel Scared because I feel Anxious, because I feel Afraid`

**Top cosine:** 0.832  |  **Top CE:** -4.2786

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -4.2786 | 0.7995 | Do not mistake clinging to fear, grief, or laziness for steadiness. | 3:8-8 |
| 2 | -6.8572 | 0.7986 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 3 | -8.1492 | 0.8272 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 4 | -8.9031 | 0.8061 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 5 | -8.9934 | 0.8320 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Scared > Insecure > Inadequate
**Query:** `I feel Scared because I feel Insecure, because I feel Inadequate`

**Top cosine:** 0.8146  |  **Top CE:** -9.4879

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.4879 | 0.8070 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 2 | -9.7272 | 0.8146 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 3 | -9.7804 | 0.8093 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 4 | -9.8012 | 0.8061 | When doubt nags, resolve it by learning — then get up and act. | 2:59-59 |
| 5 | -10.2955 | 0.8131 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Scared > Insecure > Inferior
**Query:** `I feel Scared because I feel Insecure, because I feel Inferior`

**Top cosine:** 0.8211  |  **Top CE:** -10.2306

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -10.2306 | 0.8104 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 2 | -10.2893 | 0.8133 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 3 | -10.4214 | 0.8052 | When doubt nags, resolve it by learning — then get up and act. | 2:59-59 |
| 4 | -10.4248 | 0.8211 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 5 | -10.6583 | 0.8178 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Scared > Swamped > Helpless
**Query:** `I feel Scared because I feel Swamped, because I feel Helpless`

**Top cosine:** 0.8234  |  **Top CE:** -9.412

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.4120 | 0.7943 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -10.5849 | 0.8156 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 3 | -10.6156 | 0.8234 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 4 | -10.6321 | 0.7974 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 5 | -10.7830 | 0.7924 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

#### Scared > Swamped > Small
**Query:** `I feel Scared because I feel Swamped, because I feel Small`

**Top cosine:** 0.8204  |  **Top CE:** -8.8867

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.8867 | 0.7952 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -9.8638 | 0.8098 | Bring the wandering mind back gently, little by little, without despair. | 2:66-66, 2:66-69 |
| 3 | -10.2085 | 0.8066 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 4 | -10.2696 | 0.8204 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 5 | -10.4696 | 0.7955 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

#### Scared > Rejected > Weak
**Query:** `I feel Scared because I feel Rejected, because I feel Weak`

**Top cosine:** 0.8241  |  **Top CE:** -9.9212

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.9212 | 0.8132 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 2 | -10.1203 | 0.8241 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 3 | -10.1673 | 0.8146 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 4 | -10.2594 | 0.8138 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 5 | -10.3354 | 0.7944 | When doubt nags, resolve it by learning — then get up and act. | 2:59-59 |

#### Scared > Rejected > Submissive
**Query:** `I feel Scared because I feel Rejected, because I feel Submissive`

**Top cosine:** 0.8246  |  **Top CE:** -9.1627

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.1627 | 0.8246 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 2 | -9.4781 | 0.8066 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |
| 3 | -9.8720 | 0.8154 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 4 | -9.9337 | 0.7968 | Let what is vaster than you humble you — awe is a teacher, not a threat. | 3:27-27 |
| 5 | -10.1612 | 0.8099 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Scared > Confused > Baffled
**Query:** `I feel Scared because I feel Confused, because I feel Baffled`

**Top cosine:** 0.8194  |  **Top CE:** -10.3341

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -10.3341 | 0.8194 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 2 | -10.3506 | 0.8054 | When doubt nags, resolve it by learning — then get up and act. | 2:59-59 |
| 3 | -10.5496 | 0.8188 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 4 | -10.5656 | 0.8116 | Name the state driving you — clarity, restlessness, or dullness. | 18:53-53, 18:53-56 |
| 5 | -10.8568 | 0.8061 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

#### Scared > Confused > Discouraged
**Query:** `I feel Scared because I feel Confused, because I feel Discouraged`

**Top cosine:** 0.8237  |  **Top CE:** -9.8409

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.8409 | 0.8225 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 2 | -9.9382 | 0.8237 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 3 | -9.9580 | 0.8234 | When doubt nags, resolve it by learning — then get up and act. | 2:59-59 |
| 4 | -10.0536 | 0.8088 | Name the state driving you — clarity, restlessness, or dullness. | 18:53-53, 18:53-56 |
| 5 | -10.2884 | 0.8223 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |

#### Scared > Embarrassed > Foolish
**Query:** `I feel Scared because I feel Embarrassed, because I feel Foolish`

**Top cosine:** 0.8185  |  **Top CE:** -7.559

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.5590 | 0.8031 | Do not mistake clinging to fear, grief, or laziness for steadiness. | 3:8-8 |
| 2 | -9.5661 | 0.8114 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 3 | -9.6316 | 0.8061 | When doubt nags, resolve it by learning — then get up and act. | 2:59-59 |
| 4 | -9.6809 | 0.8185 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 5 | -9.9401 | 0.8056 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |

#### Scared > Embarrassed > Shy
**Query:** `I feel Scared because I feel Embarrassed, because I feel Shy`

**Top cosine:** 0.8193  |  **Top CE:** -9.7561

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.7561 | 0.8014 | When doubt nags, resolve it by learning — then get up and act. | 2:59-59 |
| 2 | -10.0411 | 0.8157 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 3 | -10.1609 | 0.8193 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 4 | -10.2097 | 0.8053 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 5 | -10.4645 | 0.7990 | Guard the three gates of self-ruin: craving, anger, and greed. | 13:8-8 |

### JOYFUL

#### Joyful > Playful > Amused
**Query:** `I feel Joyful because I feel Playful, because I feel Amused`

**Top cosine:** 0.8076  |  **Top CE:** -5.8126

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -5.8126 | 0.8076 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 2 | -7.0898 | 0.7976 | Trust the happiness that costs effort first and sweetens with time. | 3:10-10 |
| 3 | -9.0540 | 0.8073 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 4 | -9.7625 | 0.7929 | Do not mistake clinging to fear, grief, or laziness for steadiness. | 3:8-8 |
| 5 | -9.8448 | 0.7957 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |

#### Joyful > Playful > Spirited
**Query:** `I feel Joyful because I feel Playful, because I feel Spirited`

**Top cosine:** 0.8168  |  **Top CE:** -5.8856

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -5.8856 | 0.8168 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 2 | -9.4016 | 0.8125 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 3 | -9.6869 | 0.8010 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 4 | -9.7280 | 0.8007 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 5 | -9.8440 | 0.8011 | Choose carefully what you dwell on — you become what fills your mind. | 5:1-1, 5:1-7 |

#### Joyful > Content > Peaceful
**Query:** `I feel Joyful because I feel Content, because I feel Peaceful`

**Top cosine:** 0.8259  |  **Top CE:** -5.856

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -5.8560 | 0.8122 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 2 | -7.6879 | 0.8118 | Do the needed task whether it is pleasant or not — that is freedom. | 3:5-5 |
| 3 | -8.2891 | 0.8259 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 4 | -8.5616 | 0.8132 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 5 | -9.0727 | 0.8120 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |

#### Joyful > Content > Pleasant
**Query:** `I feel Joyful because I feel Content, because I feel Pleasant`

**Top cosine:** 0.8218  |  **Top CE:** -4.9774

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -4.9774 | 0.8175 | Do the needed task whether it is pleasant or not — that is freedom. | 3:5-5 |
| 2 | -5.9658 | 0.8174 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 3 | -9.5747 | 0.8177 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 4 | -9.6787 | 0.8218 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 5 | -10.0560 | 0.8147 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |

#### Joyful > Interested > Curious
**Query:** `I feel Joyful because I feel Interested, because I feel Curious`

**Top cosine:** 0.8169  |  **Top CE:** -8.894

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.8940 | 0.8056 | Swap a craving for something better; suppression leaves longing. | 2:42-42 |
| 2 | -9.4084 | 0.8151 | Choose carefully what you dwell on — you become what fills your mind. | 5:1-1, 5:1-7 |
| 3 | -10.0160 | 0.7963 | When doubt nags, resolve it by learning — then get up and act. | 2:59-59 |
| 4 | -10.5346 | 0.8169 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 5 | -10.7608 | 0.8026 | Name the state driving you — clarity, restlessness, or dullness. | 18:53-53, 18:53-56 |

#### Joyful > Interested > Inquisitive
**Query:** `I feel Joyful because I feel Interested, because I feel Inquisitive`

**Top cosine:** 0.8139  |  **Top CE:** -6.5958

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -6.5958 | 0.7997 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 2 | -10.1903 | 0.8087 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 3 | -10.2855 | 0.8042 | Choose carefully what you dwell on — you become what fills your mind. | 5:1-1, 5:1-7 |
| 4 | -10.6050 | 0.8139 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 5 | -10.7007 | 0.8023 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |

#### Joyful > Proud > Achieved
**Query:** `I feel Joyful because I feel Proud, because I feel Achieved`

**Top cosine:** 0.8004  |  **Top CE:** -5.6127

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -5.6127 | 0.7975 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 2 | -6.6709 | 0.7911 | Trust the happiness that costs effort first and sweetens with time. | 3:10-10 |
| 3 | -9.0406 | 0.8004 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 4 | -9.2258 | 0.7934 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 5 | -10.7848 | 0.7909 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Joyful > Proud > Confident
**Query:** `I feel Joyful because I feel Proud, because I feel Confident`

**Top cosine:** 0.8088  |  **Top CE:** -6.2264

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -6.2264 | 0.8008 | Trust the happiness that costs effort first and sweetens with time. | 3:10-10 |
| 2 | -8.5904 | 0.8067 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 3 | -8.6626 | 0.8088 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 4 | -9.8939 | 0.8070 | Do not mistake clinging to fear, grief, or laziness for steadiness. | 3:8-8 |
| 5 | -10.5988 | 0.8029 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Joyful > Excited > Eager
**Query:** `I feel Joyful because I feel Excited, because I feel Eager`

**Top cosine:** 0.8155  |  **Top CE:** -7.2461

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.2461 | 0.8155 | Trust the happiness that costs effort first and sweetens with time. | 3:10-10 |
| 2 | -9.8460 | 0.8054 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 3 | -10.5877 | 0.7985 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 4 | -10.8069 | 0.7980 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 5 | -10.8113 | 0.7992 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |

#### Joyful > Excited > Energetic
**Query:** `I feel Joyful because I feel Excited, because I feel Energetic`

**Top cosine:** 0.8092  |  **Top CE:** -6.4006

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -6.4006 | 0.8004 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 2 | -7.0362 | 0.8068 | Trust the happiness that costs effort first and sweetens with time. | 3:10-10 |
| 3 | -9.5440 | 0.8033 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 4 | -10.3730 | 0.7983 | Do not mistake clinging to fear, grief, or laziness for steadiness. | 3:8-8 |
| 5 | -10.7692 | 0.8092 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Joyful > Cheerful > Delightful
**Query:** `I feel Joyful because I feel Cheerful, because I feel Delightful`

**Top cosine:** 0.8078  |  **Top CE:** -2.9495

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -2.9495 | 0.7912 | Eat what builds life and cheerfulness, not what burns or deadens. | 3:2-2, 4:10-13, 5:29-29 |
| 2 | -4.8570 | 0.8078 | Trust the happiness that costs effort first and sweetens with time. | 3:10-10 |
| 3 | -5.4964 | 0.8077 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 4 | -9.1813 | 0.7998 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 5 | -9.2668 | 0.7920 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |

#### Joyful > Cheerful > Optimistic
**Query:** `I feel Joyful because I feel Cheerful, because I feel Optimistic`

**Top cosine:** 0.8125  |  **Top CE:** -4.2401

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -4.2401 | 0.8125 | Trust the happiness that costs effort first and sweetens with time. | 3:10-10 |
| 2 | -5.0819 | 0.7953 | Measure another's pain and joy as if it were your own. | 8:10-10, 8:9-19 |
| 3 | -8.8644 | 0.7953 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 4 | -9.1869 | 0.7970 | Do not mistake clinging to fear, grief, or laziness for steadiness. | 3:8-8 |
| 5 | -9.1906 | 0.7935 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |

### POWERFUL

#### Powerful > Respected > Valuable
**Query:** `I feel Powerful because I feel Respected, because I feel Valuable`

**Top cosine:** 0.824  |  **Top CE:** -8.4692

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.4692 | 0.8240 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 2 | -8.9196 | 0.8144 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 3 | -10.0102 | 0.8055 | Choose carefully what you dwell on — you become what fills your mind. | 5:1-1, 5:1-7 |
| 4 | -10.4818 | 0.8031 | Play your part fully while knowing larger forces carry the outcome. | 3:30-30 |
| 5 | -11.0026 | 0.8170 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Powerful > Respected > Valued
**Query:** `I feel Powerful because I feel Respected, because I feel Valued`

**Top cosine:** 0.8234  |  **Top CE:** -8.7159

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.7159 | 0.8234 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 2 | -9.4380 | 0.8109 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 3 | -10.4074 | 0.8020 | Choose carefully what you dwell on — you become what fills your mind. | 5:1-1, 5:1-7 |
| 4 | -10.5341 | 0.8012 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 5 | -11.1129 | 0.8146 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Powerful > Courageous > Daring
**Query:** `I feel Powerful because I feel Courageous, because I feel Daring`

**Top cosine:** 0.8229  |  **Top CE:** -7.694

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.6940 | 0.8229 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 2 | -8.0162 | 0.7985 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 3 | -8.0814 | 0.7945 | Dare to be the one in a thousand who sincerely strives. | 2:1-1, 2:1-10 |
| 4 | -9.3543 | 0.8065 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 5 | -9.4660 | 0.7982 | Play your part fully while knowing larger forces carry the outcome. | 3:30-30 |

#### Powerful > Courageous > Bold
**Query:** `I feel Powerful because I feel Courageous, because I feel Bold`

**Top cosine:** 0.8189  |  **Top CE:** -8.3477

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.3477 | 0.8021 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 2 | -8.4600 | 0.7924 | Dare to be the one in a thousand who sincerely strives. | 2:1-1, 2:1-10 |
| 3 | -8.7566 | 0.8189 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 4 | -9.7494 | 0.8086 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |
| 5 | -9.8314 | 0.7947 | Play your part fully while knowing larger forces carry the outcome. | 3:30-30 |

#### Powerful > Proud > Achieved
**Query:** `I feel Powerful because I feel Proud, because I feel Achieved`

**Top cosine:** 0.8168  |  **Top CE:** -7.4193

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.4193 | 0.8012 | See every excellence you meet as a glimpse of something greater. | 6:45-45 |
| 2 | -9.1246 | 0.8052 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 3 | -9.2966 | 0.8028 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 4 | -10.4701 | 0.8018 | Play your part fully while knowing larger forces carry the outcome. | 3:30-30 |
| 5 | -10.8883 | 0.8168 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Powerful > Proud > Important
**Query:** `I feel Powerful because I feel Proud, because I feel Important`

**Top cosine:** 0.8204  |  **Top CE:** -9.1181

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.1181 | 0.8148 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 2 | -9.1400 | 0.8046 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 3 | -9.8960 | 0.7983 | Let what is vaster than you humble you — awe is a teacher, not a threat. | 3:27-27 |
| 4 | -10.4110 | 0.8052 | Play your part fully while knowing larger forces carry the outcome. | 3:30-30 |
| 5 | -10.8088 | 0.8204 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Powerful > Creative > Ingenious
**Query:** `I feel Powerful because I feel Creative, because I feel Ingenious`

**Top cosine:** 0.795  |  **Top CE:** -8.9436

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.9436 | 0.7940 | See every excellence you meet as a glimpse of something greater. | 6:45-45 |
| 2 | -9.7836 | 0.7871 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 3 | -10.1985 | 0.7898 | Choose carefully what you dwell on — you become what fills your mind. | 5:1-1, 5:1-7 |
| 4 | -10.5036 | 0.7950 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 5 | -11.0233 | 0.7903 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Powerful > Creative > Versatile
**Query:** `I feel Powerful because I feel Creative, because I feel Versatile`

**Top cosine:** 0.7992  |  **Top CE:** -9.1515

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.1515 | 0.7834 | See every excellence you meet as a glimpse of something greater. | 6:45-45 |
| 2 | -9.8391 | 0.7992 | Choose carefully what you dwell on — you become what fills your mind. | 5:1-1, 5:1-7 |
| 3 | -10.0279 | 0.7847 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 4 | -10.5457 | 0.7963 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 5 | -11.1404 | 0.7972 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Powerful > Aware > Present
**Query:** `I feel Powerful because I feel Aware, because I feel Present`

**Top cosine:** 0.8294  |  **Top CE:** -9.4167

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -9.4167 | 0.8171 | Choose carefully what you dwell on — you become what fills your mind. | 5:1-1, 5:1-7 |
| 2 | -10.0362 | 0.8132 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 3 | -10.6061 | 0.8117 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 4 | -10.7626 | 0.8070 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 5 | -11.0022 | 0.8294 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Powerful > Aware > Focused
**Query:** `I feel Powerful because I feel Aware, because I feel Focused`

**Top cosine:** 0.8352  |  **Top CE:** -8.0799

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.0799 | 0.8146 | Choose carefully what you dwell on — you become what fills your mind. | 5:1-1, 5:1-7 |
| 2 | -9.6997 | 0.8036 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 3 | -9.9131 | 0.8116 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 4 | -10.3350 | 0.8073 | Notice where your mind lingers — brooding ripens into anger and ruin. | 2:43-43 |
| 5 | -10.9615 | 0.8352 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Powerful > Confident > Capable
**Query:** `I feel Powerful because I feel Confident, because I feel Capable`

**Top cosine:** 0.8257  |  **Top CE:** -7.6573

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.6573 | 0.8237 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 2 | -8.8222 | 0.8064 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 3 | -9.6798 | 0.8093 | Play your part fully while knowing larger forces carry the outcome. | 3:30-30 |
| 4 | -9.9140 | 0.8048 | Let what is vaster than you humble you — awe is a teacher, not a threat. | 3:27-27 |
| 5 | -10.8126 | 0.8257 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Powerful > Confident > Secure
**Query:** `I feel Powerful because I feel Confident, because I feel Secure`

**Top cosine:** 0.8253  |  **Top CE:** -8.6165

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.6165 | 0.8088 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 2 | -10.1203 | 0.8007 | Do not mistake clinging to fear, grief, or laziness for steadiness. | 3:8-8 |
| 3 | -10.1910 | 0.8021 | Keep company that sharpens you — growth is easier among the committed. | 4:19-19 |
| 4 | -10.4144 | 0.8076 | Play your part fully while knowing larger forces carry the outcome. | 3:30-30 |
| 5 | -11.0634 | 0.8253 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

### PEACEFUL

#### Peaceful > Thankful > Grateful
**Query:** `I feel Peaceful because I feel Thankful, because I feel Grateful`

**Top cosine:** 0.8261  |  **Top CE:** -7.0409

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.0409 | 0.8135 | Do the needed task whether it is pleasant or not — that is freedom. | 3:5-5 |
| 2 | -8.0388 | 0.8260 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 3 | -8.9309 | 0.8151 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 4 | -9.1127 | 0.8261 | Practice the quiet virtues: gentleness, honesty, modesty, forgiveness. | 2:19-19, 2:19-26 |
| 5 | -9.4261 | 0.8125 | Bring the wandering mind back gently, little by little, without despair. | 2:66-66, 2:66-69 |

#### Peaceful > Thankful > Blessed
**Query:** `I feel Peaceful because I feel Thankful, because I feel Blessed`

**Top cosine:** 0.8289  |  **Top CE:** -7.9165

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.9165 | 0.8164 | Do the needed task whether it is pleasant or not — that is freedom. | 3:5-5 |
| 2 | -8.4123 | 0.8219 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 3 | -8.5472 | 0.8289 | Practice the quiet virtues: gentleness, honesty, modesty, forgiveness. | 2:19-19, 2:19-26 |
| 4 | -9.2219 | 0.8132 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 5 | -10.4305 | 0.8102 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |

#### Peaceful > Loving > Tender
**Query:** `I feel Peaceful because I feel Loving, because I feel Tender`

**Top cosine:** 0.8363  |  **Top CE:** -8.0317

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.0317 | 0.8363 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -8.2600 | 0.8298 | Practice the quiet virtues: gentleness, honesty, modesty, forgiveness. | 2:19-19, 2:19-26 |
| 3 | -8.4557 | 0.8167 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 4 | -9.9309 | 0.8127 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 5 | -10.5278 | 0.8204 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Peaceful > Loving > Empathic
**Query:** `I feel Peaceful because I feel Loving, because I feel Empathic`

**Top cosine:** 0.8242  |  **Top CE:** -8.4754

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.4754 | 0.8228 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -8.8477 | 0.8165 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 3 | -8.9086 | 0.8242 | Practice the quiet virtues: gentleness, honesty, modesty, forgiveness. | 2:19-19, 2:19-26 |
| 4 | -9.3231 | 0.8135 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 5 | -10.2883 | 0.8139 | Bring the wandering mind back gently, little by little, without despair. | 2:66-66, 2:66-69 |

#### Peaceful > Trusting > Receptive
**Query:** `I feel Peaceful because I feel Trusting, because I feel Receptive`

**Top cosine:** 0.8328  |  **Top CE:** -7.0127

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.0127 | 0.8318 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -8.3733 | 0.8319 | Practice the quiet virtues: gentleness, honesty, modesty, forgiveness. | 2:19-19, 2:19-26 |
| 3 | -8.7721 | 0.8166 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 4 | -8.8174 | 0.8328 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 5 | -9.8386 | 0.8192 | Bring the wandering mind back gently, little by little, without despair. | 2:66-66, 2:66-69 |

#### Peaceful > Trusting > Patient
**Query:** `I feel Peaceful because I feel Trusting, because I feel Patient`

**Top cosine:** 0.8386  |  **Top CE:** -6.1378

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -6.1378 | 0.8386 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -7.7144 | 0.8289 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 3 | -7.8114 | 0.8318 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 4 | -7.8743 | 0.8337 | Practice the quiet virtues: gentleness, honesty, modesty, forgiveness. | 2:19-19, 2:19-26 |
| 5 | -8.0454 | 0.8349 | Trust the happiness that costs effort first and sweetens with time. | 3:10-10 |

#### Peaceful > Nurturing > Supportive
**Query:** `I feel Peaceful because I feel Nurturing, because I feel Supportive`

**Top cosine:** 0.8278  |  **Top CE:** -8.0502

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.0502 | 0.8224 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -8.1807 | 0.8212 | Do the needed task whether it is pleasant or not — that is freedom. | 3:5-5 |
| 3 | -8.2951 | 0.8142 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 4 | -8.9611 | 0.8278 | Practice the quiet virtues: gentleness, honesty, modesty, forgiveness. | 2:19-19, 2:19-26 |
| 5 | -10.5408 | 0.8126 | Keep company that sharpens you — growth is easier among the committed. | 4:19-19 |

#### Peaceful > Nurturing > Caring
**Query:** `I feel Peaceful because I feel Nurturing, because I feel Caring`

**Top cosine:** 0.8319  |  **Top CE:** -7.9592

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.9592 | 0.8290 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -8.8362 | 0.8169 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 3 | -9.0647 | 0.8194 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 4 | -9.1446 | 0.8319 | Practice the quiet virtues: gentleness, honesty, modesty, forgiveness. | 2:19-19, 2:19-26 |
| 5 | -10.4927 | 0.8199 | Bring the wandering mind back gently, little by little, without despair. | 2:66-66, 2:66-69 |

#### Peaceful > Serene > Calm
**Query:** `I feel Peaceful because I feel Serene, because I feel Calm`

**Top cosine:** 0.8464  |  **Top CE:** -4.6607

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -4.6607 | 0.8259 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 2 | -5.9610 | 0.8464 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 3 | -6.7189 | 0.8251 | Practice the quiet virtues: gentleness, honesty, modesty, forgiveness. | 2:19-19, 2:19-26 |
| 4 | -8.7210 | 0.8252 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 5 | -9.8254 | 0.8246 | When dread makes your body shake, admit it — even heroes tremble. | 2:3-3 |

#### Peaceful > Serene > Content
**Query:** `I feel Peaceful because I feel Serene, because I feel Content`

**Top cosine:** 0.8407  |  **Top CE:** -7.7906

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -7.7906 | 0.8407 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -8.1323 | 0.8256 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 3 | -8.4861 | 0.8234 | Practice the quiet virtues: gentleness, honesty, modesty, forgiveness. | 2:19-19, 2:19-26 |
| 4 | -9.4166 | 0.8233 | Choose carefully what you dwell on — you become what fills your mind. | 5:1-1, 5:1-7 |
| 5 | -9.9693 | 0.8242 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |

#### Peaceful > Hopeful > Optimistic
**Query:** `I feel Peaceful because I feel Hopeful, because I feel Optimistic`

**Top cosine:** 0.8215  |  **Top CE:** -8.1428

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.1428 | 0.8215 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -8.4934 | 0.8143 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 3 | -9.1373 | 0.8132 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |
| 4 | -9.4894 | 0.8093 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 5 | -9.8377 | 0.8092 | Practice the quiet virtues: gentleness, honesty, modesty, forgiveness. | 2:19-19, 2:19-26 |

#### Peaceful > Hopeful > Inspired
**Query:** `I feel Peaceful because I feel Hopeful, because I feel Inspired`

**Top cosine:** 0.8222  |  **Top CE:** -8.6861

| Rank (CE) | CE Score | Cosine | Lesson | Verses |
|-----------|---------|--------|--------|--------|
| 1 | -8.6861 | 0.8037 | Endure discomfort calmly — like weather, it arrives and passes. | 2:22-22, 8:18-18 |
| 2 | -9.2964 | 0.8222 | Start from your honest motive — every sincere beginning is noble. | 2:7-7, 2:7-16 |
| 3 | -9.4650 | 0.8103 | Before speaking, check: is it true, kind, useful, and calm? | 3:3-3 |
| 4 | -10.0827 | 0.8118 | Practice the quiet virtues: gentleness, honesty, modesty, forgiveness. | 2:19-19, 2:19-26 |
| 5 | -10.1022 | 0.8163 | Measure your wisdom in humility, patience, and self-restraint. | 2:58-58, 2:56-60 |

---

## Differentiation Analysis

Emotion pairs where the #1 CE-ranked lesson is identical:

| Emotion A | Emotion B | Shared Lesson ID | Lesson Text |
|-----------|-----------|-----------------|-------------|
| Sad > Lonely > Isolated | Sad > Lonely > Abandoned | 37 | Bring the wandering mind back gently, little by little, with |
| Sad > Vulnerable > Fragile | Sad > Vulnerable > Victimized | 7 | Endure discomfort calmly — like weather, it arrives and pass |
| Sad > Despair > Powerless | Sad > Guilty > Ashamed | 65 | Guard the three gates of self-ruin: craving, anger, and gree |
| Sad > Lonely > Isolated | Sad > Depressed > Empty | 37 | Bring the wandering mind back gently, little by little, with |
| Sad > Despair > Grief | Sad > Hurt > Agonized | 38 | Measure another's pain and joy as if it were your own. |
| Sad > Depressed > Inferior | Mad > Critical > Judging | 17 | Notice where your mind lingers — brooding ripens into anger  |
| Sad > Depressed > Inferior | Mad > Distant > Withdrawn | 17 | Notice where your mind lingers — brooding ripens into anger  |
| Sad > Depressed > Inferior | Mad > Distant > Numb | 17 | Notice where your mind lingers — brooding ripens into anger  |
| Sad > Depressed > Inferior | Mad > Frustrated > Annoyed | 17 | Notice where your mind lingers — brooding ripens into anger  |
| Sad > Despair > Powerless | Mad > Frustrated > Bitter | 65 | Guard the three gates of self-ruin: craving, anger, and gree |
| Sad > Depressed > Inferior | Mad > Aggressive > Hostile | 17 | Notice where your mind lingers — brooding ripens into anger  |
| Sad > Depressed > Inferior | Mad > Aggressive > Furious | 17 | Notice where your mind lingers — brooding ripens into anger  |
| Sad > Depressed > Inferior | Mad > Hateful > Violated | 17 | Notice where your mind lingers — brooding ripens into anger  |
| Sad > Despair > Grief | Mad > Hurt > Jealous | 38 | Measure another's pain and joy as if it were your own. |
| Sad > Despair > Grief | Mad > Hurt > Bashful | 38 | Measure another's pain and joy as if it were your own. |
| Sad > Vulnerable > Fragile | Scared > Anxious > Worried | 7 | Endure discomfort calmly — like weather, it arrives and pass |
| Sad > Despair > Powerless | Scared > Insecure > Inadequate | 65 | Guard the three gates of self-ruin: craving, anger, and gree |
| Sad > Despair > Powerless | Scared > Insecure > Inferior | 65 | Guard the three gates of self-ruin: craving, anger, and gree |
| Sad > Vulnerable > Fragile | Scared > Swamped > Helpless | 7 | Endure discomfort calmly — like weather, it arrives and pass |
| Sad > Vulnerable > Fragile | Scared > Swamped > Small | 7 | Endure discomfort calmly — like weather, it arrives and pass |
| Sad > Despair > Powerless | Scared > Rejected > Weak | 65 | Guard the three gates of self-ruin: craving, anger, and gree |
| Scared > Confused > Baffled | Scared > Confused > Discouraged | 1 | When dread makes your body shake, admit it — even heroes tre |
| Scared > Anxious > Afraid | Scared > Embarrassed > Foolish | 72 | Do not mistake clinging to fear, grief, or laziness for stea |
| Mad > Critical > Skeptical | Scared > Embarrassed > Shy | 29 | When doubt nags, resolve it by learning — then get up and ac |
| Sad > Despair > Grief | Joyful > Playful > Amused | 38 | Measure another's pain and joy as if it were your own. |
| Sad > Despair > Grief | Joyful > Playful > Spirited | 38 | Measure another's pain and joy as if it were your own. |
| Sad > Despair > Grief | Joyful > Content > Peaceful | 38 | Measure another's pain and joy as if it were your own. |
| Scared > Rejected > Submissive | Joyful > Interested > Curious | 16 | Swap a craving for something better; suppression leaves long |
| Sad > Despair > Grief | Joyful > Interested > Inquisitive | 38 | Measure another's pain and joy as if it were your own. |
| Sad > Despair > Grief | Joyful > Proud > Achieved | 38 | Measure another's pain and joy as if it were your own. |
| Joyful > Proud > Confident | Joyful > Excited > Eager | 73 | Trust the happiness that costs effort first and sweetens wit |
| Sad > Despair > Grief | Joyful > Excited > Energetic | 38 | Measure another's pain and joy as if it were your own. |
| Joyful > Proud > Confident | Joyful > Cheerful > Optimistic | 73 | Trust the happiness that costs effort first and sweetens wit |
| Powerful > Respected > Valuable | Powerful > Respected > Valued | 59 | Measure your wisdom in humility, patience, and self-restrain |
| Powerful > Respected > Valuable | Powerful > Courageous > Daring | 59 | Measure your wisdom in humility, patience, and self-restrain |
| Sad > Guilty > Remorse | Powerful > Courageous > Bold | 43 | Start from your honest motive — every sincere beginning is n |
| Sad > Guilty > Remorse | Powerful > Proud > Important | 43 | Start from your honest motive — every sincere beginning is n |
| Powerful > Proud > Achieved | Powerful > Creative > Ingenious | 51 | See every excellence you meet as a glimpse of something grea |
| Powerful > Proud > Achieved | Powerful > Creative > Versatile | 51 | See every excellence you meet as a glimpse of something grea |
| Powerful > Aware > Present | Powerful > Aware > Focused | 45 | Choose carefully what you dwell on — you become what fills y |
| Powerful > Respected > Valuable | Powerful > Confident > Capable | 59 | Measure your wisdom in humility, patience, and self-restrain |
| Powerful > Respected > Valuable | Powerful > Confident > Secure | 59 | Measure your wisdom in humility, patience, and self-restrain |
| Joyful > Content > Pleasant | Peaceful > Thankful > Grateful | 70 | Do the needed task whether it is pleasant or not — that is f |
| Joyful > Content > Pleasant | Peaceful > Thankful > Blessed | 70 | Do the needed task whether it is pleasant or not — that is f |
| Sad > Vulnerable > Fragile | Peaceful > Loving > Tender | 7 | Endure discomfort calmly — like weather, it arrives and pass |
| Sad > Vulnerable > Fragile | Peaceful > Loving > Empathic | 7 | Endure discomfort calmly — like weather, it arrives and pass |
| Sad > Vulnerable > Fragile | Peaceful > Trusting > Receptive | 7 | Endure discomfort calmly — like weather, it arrives and pass |
| Sad > Vulnerable > Fragile | Peaceful > Trusting > Patient | 7 | Endure discomfort calmly — like weather, it arrives and pass |
| Sad > Vulnerable > Fragile | Peaceful > Nurturing > Supportive | 7 | Endure discomfort calmly — like weather, it arrives and pass |
| Sad > Vulnerable > Fragile | Peaceful > Nurturing > Caring | 7 | Endure discomfort calmly — like weather, it arrives and pass |
| Sad > Vulnerable > Fragile | Peaceful > Serene > Content | 7 | Endure discomfort calmly — like weather, it arrives and pass |
| Sad > Vulnerable > Fragile | Peaceful > Hopeful > Optimistic | 7 | Endure discomfort calmly — like weather, it arrives and pass |
| Sad > Vulnerable > Fragile | Peaceful > Hopeful > Inspired | 7 | Endure discomfort calmly — like weather, it arrives and pass |

---

## Notes for LLM Analysis

When reviewing these results, consider:
1. **Relevance:** Does the top lesson make sense for someone feeling this emotion?
2. **Differentiation:** Do similar emotions (e.g., Isolated vs Abandoned) get meaningfully different lessons?
3. **Positive vs Negative:** Do positive emotions (Joyful, Peaceful) get affirming lessons vs corrective ones?
4. **Score gaps:** Large CE score drops from #1 to #2 suggest strong matches; flat scores suggest ambiguity.
5. **Query format:** The query is `I feel X because I feel Y, because I feel Z` — consider if this phrasing helps or hurts semantic matching.
