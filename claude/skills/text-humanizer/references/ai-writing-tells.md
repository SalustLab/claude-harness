# AI Writing Tells Reference (2023-2026)

Distilled from Wikipedia's field guides [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and [Wikipedia:Signs of AI writing/Style](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Style) (retrieved 2026-12-11, CC BY-SA 4.0).

Use this reference to diagnose AI writing patterns accurately without over-flagging ordinary human prose. These indicators are **descriptive observations, not rigid rules**: single occurrences are often coincidental, while **clusters of co-occurring tells** are strong signals.

---

## 1. Core Mechanism: Regression to the Mean

LLMs predict statistically likely continuations and undergo RLHF tuning for broadly palatable prose. As a result, they routinely:

- Smooth away specific, unusual, verifiable facts (statistically rare).
- Substitute generic, positive, important-sounding statements (statistically common) that could apply to almost any topic.
- Produce prose that sounds increasingly emphatic while becoming progressively blurrier.

Because surface fixes alone can hide deeper substance flaws (unsupported synthesis, fabricated references, missing specifics), always check whether a tell masks an underlying factual gap.

---

## 2. Content and Rhetorical Inflation

### 2.1 Undue Emphasis on Significance, Legacy, and Broader Trends
Inflating ordinary facts (even etymology or minor milestones) into historical shifts or cultural emblems. Sometimes prefixed with a brief hedge ("Though it saw only limited application, it contributes to the broader history..."). In biology/environment topics, frequently adds unsolicited ecosystem or conservation sermons.

- **EN tells**: `stands/serves as`, `is a testament/reminder`, `a crucial/pivotal/vital/significant/key role/moment`, `underscores/highlights its importance/significance`, `reflects broader`, `symbolizing its ongoing/enduring/lasting`, `contributing to the`, `setting the stage for`, `marking/shaping the`, `represents/marks a shift`, `key turning point`, `evolving landscape`, `focal point`, `indelible mark`, `deeply rooted`, `forms part of the wider`, `distinction [matters/is important] because`.
- **PT-BR tells**: `marca um momento decisivo/crucial`, `representa uma mudança significativa`, `reflete uma tendência mais ampla`, `é um testemunho de`, `deixou uma marca indelével`, `desempenha um papel fundamental/central`, `faz parte de um movimento maior`, `prepara o terreno para`.

### 2.2 Claims of Influencing Broader Discussions or Debates
Situating a subject inside vague public or philosophical debates, often combined with the Rule of Three.

- **EN tells**: `has/have shaped conversations/discussions/debate about`, `generated debate about X, Y, and Z`, `prompted broader reflection on`, `raising philosophical questions about`, `contributed to wider discussions`.
- **PT-BR tells**: `gerou debates sobre`, `moldou discussões sobre`, `provocou reflexões mais amplas sobre`, `levantou questões sobre X, Y e Z`.

### 2.3 Canned Emphasis on Notability, Media Coverage, and Primary-Source Identification
- **Media-landscape name-dropping (mid-2025 to mid-2026)**: trying to prove importance by classifying sources (`independent coverage`, `local/regional/national media outlets`, `trade publications`, `extensively documented across`, `featured/profiled/cited in`).
- **Stilted source identification (2026+ major tell)**: repeatedly centering *how a source identifies* a fact instead of stating the fact directly (`Databases/records/listings/filings/CVs identify/list/describe X as...`, `The article identified X as...`, `His institutional record also lists...`, `is listed in`).
- **Online presence cliché**: `maintains an active / a strong digital presence`, `maintains a social media presence` (PT: `mantém uma presença digital ativa / forte nas redes sociais`).

### 2.4 Superficial Analyses via Trailing Participle Clauses
Appending an unsubstantiated present-participle (`-ing`) or PT gerund gloss at the end of factual sentences to fake analytical depth.

- **EN tells**: `...highlighting/underscoring/emphasizing...`, `...ensuring...`, `...reflecting/symbolizing...`, `...contributing to...`, `...cultivating/fostering...`, `...encompassing...`, `...enhancing...`, `valuable insights`, `align/resonate with`.
- **PT-BR tells**: `...destacando/sublinhando/enfatizando...`, `...garantindo...`, `...refletindo/simbolizando...`, `...contribuindo para...`, `...fomentando/cultivando...`, `...proporcionando insights valiosos`, `alinhar-se/ressoar com`.

### 2.5 Vague Expression of Connection or Association (2026+ Major Tell)
Avoiding direct roles or relationships in favor of fuzzy link phrases.

- **EN tells**: `in connection with/to`, `connected with/to`, `in association with`, `associated with` (especially `particularly/widely associated with`), e.g. "associated with leadership of X" instead of "CEO of X".
- **PT-BR tells**: `associado a`, `em conexão com`, `em associação com`, `vinculado a` used when a concrete verb (`liderou`, `ensinou`, `criou`, `participou de`) is accurate.

### 2.6 Vague Attributions and Overgeneralization of Opinions
Attributing views to phantom authorities or inflating 1-2 sources into a consensus.

- **EN tells**: `Industry reports`, `Observers have cited`, `Experts argue`, `Some critics argue`, `several sources/publications` (citing only one or two), `described in scholarship`, `modern researchers treat`, misleading `such as` before an exhaustive list.
- **PT-BR tells**: `Especialistas apontam`, `Observadores destacam`, `Críticos argumentam`, `Diversas fontes` (quando há apenas uma), `tais como` antes de lista exaustiva.

### 2.7 Formulaic "Challenges and Future Prospects" and "Awards and Recognition" Outlines
- Rigid closing pattern: *"Despite its [positive qualities], X faces several challenges..."* -> list -> *"Despite these challenges, [vague optimism / continues to thrive / positions it for the future]"*. (Normal discussion of real challenges is fine; the tell is the rigid sandwich formula.)
- Binary `"X and Y"` headings, especially `"Awards and recognition"`, `"Challenges and future directions"`, `"Legacy and impact"`.

### 2.8 Promotional / Travel-Guide Puffery (Peak 2023-2025, Still Recurring)
Press-release or brochure diction slipping into informative prose.

- **EN tells**: `boasts a`, `vibrant`, `rich`, `profound`, `enhancing`, `showcasing`, `exemplifies`, `commitment to`, `natural beauty`, `nestled`, `in the heart of`, `groundbreaking`, `renowned`, `featuring`, `diverse array`, `breathtaking`, `seamlessly`.
- **PT-BR tells**: `vibrante`, `rico patrimônio`, `no coração de`, `aninhado`, `inovador/revolucionário`, `renomado`, `ampla gama`, `compromisso com a excelência`, `de tirar o fôlego`, `de forma fluida/perfeita`.

### 2.9 Formulaic Section Summaries and Conclusions
Restating what was just written at the end of sections or short texts.

- **EN tells**: `In summary,`, `In conclusion,`, `Overall,`, or an unnecessary `Conclusion` heading on short pieces.
- **PT-BR tells**: `Em resumo,`, `Em conclusão,`, `De modo geral,`, `Em suma,` repetindo parágrafos imediatamente anteriores.

---

## 3. Language, Lexicon, and Syntax

### 3.1 High Density of "AI Vocabulary" Words (By Model Era)
Single occurrences can be normal; clusters and co-occurrence are strong tells. Keep context literal vs. figurative in mind (e.g., `underscore` as a character or musical term is not an AI tell; synonyms of listed words are not automatically tells).

- **2023 to mid-2024 (GPT-4 era)**: `Additionally` (sentence-initial), `boasts`, `bolstered`, `crucial`, `delve`, `emphasizing`, `enduring`, `garner`, `intricate/intricacies`, `interplay`, `key`, `landscape` (abstract), `meticulously`, `pivotal`, `underscore` (verb), `tapestry` (abstract), `testament`, `valuable`, `vibrant`.
- **Mid-2024 to mid-2025 (GPT-4o era)**: `align with`, `bolstered`, `crucial`, `emphasizing`, `enhance`, `enduring`, `fostering`, `highlighting`, `pivotal`, `showcasing`, `underscore`, `vibrant`.
- **Mid-2025 to mid-2026 (GPT-5 era)**: `emphasizing`, `enhance`, `highlighting`, `showcasing`, `deep dive`, `robust`, plus media-notability phrasing.
- **Mid-2026 onward (GPT-6 era)**: `challenge`, `clearer`, `dependable`, `echoed`, `foster`, `leverage`, `matters`, `multifaceted`, `practical`, `prioritize`, `quietly`, `steady`, `universally`, often paired with short, uniform 8-20 word sentences using only periods and commas.
- **Model-specific idiolects**: ChatGPT and Grok skew longer and more context-inflated; Claude and Gemini skew somewhat more concise; Grok frequently overuses pseudo-scientific terms (`causal`, `empirical`, `correlate`, `underscore`).

### 3.2 Avoidance of Basic Copulatives (`is` / `are` / `has`)
Replacing direct `is`/`are`/`has` statements with inflated or marketing verbs, especially common in AI copyedits.

- **Copula replacements**: `serves as a`, `stands as a`, `marks the`, `functions as`, `operates as`, `represents a`, `holds the distinction of being`, `refers to` (for concrete entities), `ventured into X as` (instead of `was a`).
- **`has` replacements**: `boasts`, `features`, `maintains`, `offers`. (Do not confuse with auxiliary `has` in present perfect.)
- **PT-BR equivalents**: `atua como`, `serve como`, `funciona como`, `posiciona-se como`, `conta com`, `apresenta`, `ostenta` no lugar de `é`, `foi`, `tem`.

### 3.3 Negative Parallelisms (All Three Forms)
Compulsively framing ordinary facts as if correcting an imagined misconception:

1. **Not just X, but also Y**: `not only ... but also`, `isn't just X — it's Y`, `doesn't just X; it Y` (PT: `não apenas X, mas também Y`, `não se trata apenas de X, mas de Y`).
2. **Not X, but Y**: `It's not X, it's Y`, `not a mirror, but a portal`, `no X, no Y, just Z` (PT: `não é X, é Y`, `sem X, sem Y, apenas Z`).
3. **Y rather than X** (especially common in 2025-2026 output): `prioritizing Y rather than X`, `acts as Y rather than X`, `rather than simply X, it Y` (PT: `Y em vez de X`, `ao invés de apenas X, Y`).

### 3.4 Rule of Three
Overusing rhythmic triads (`adjective, adjective, and adjective`; `phrase, phrase, and phrase`) to make thin points look thorough, which is especially jarring in brief summaries, emails, or technical prose.

### 3.5 Awkward Meta-Definitions in Leads
Treating broad, descriptive, or list-style titles as proper nouns or dictionary entries (`"Historic churches of X refers to..."`, `"List of Y is a curated compilation..."`).

### 3.6 Forced Lexical Diversity ("Elegant Variation")
Cycling through inflated synonyms for the same entity across neighboring sentences (`constraints` -> `confines` -> `norms`; `artists` -> `non-conformists` -> `like-minded creators` -> `avant-garde figures`).
*Caveat*: Speakers of Romance languages (Portuguese, Italian, French, Spanish) are often taught in school to avoid word repetition. Remove strained, pompous synonym swaps rather than forcing clumsy repetition.

---

## 4. Style, Formatting, and Punctuation

### 4.1 Punctuation Pendulum (Em-Dash Spam vs. 2026 Overcorrection)
- **2022 to Sept 2026 (em-dash overuse)**: heavy use of em dashes (`—`, often spaced ` — `) to punch up contrasts where commas, parentheses, or colons belong. (Still seen frequently in Claude and older GPT outputs.)
- **Post-Sept 2026 (hard-coded em-dash suppression)**: models suppressing em dashes altogether often drop *all* varied punctuation, producing uniform, choppy 8-20 word sentences built solely with periods and commas.
- **Target**: natural sentence-length variety and genre-appropriate punctuation.

### 4.2 Overuse of Boldface
Mechanically bolding key concepts throughout prose paragraphs like a slide deck or "key takeaways" sheet.

### 4.3 Inline-Header Vertical Lists
Converting narrative prose into bulleted or numbered lists formatted as `- **Topic Label:** explanation...` (or stacked bold micro-headings with no bullets). Legitimate in reference docs or checklists; a strong AI tell in essays, articles, bios, and emails.

### 4.4 Heading Quirks
- **Title Case** in section headings where sentence case is standard (especially noticeable in Portuguese and encyclopedic prose).
- Redundant H1 title headings, skipped heading levels (`H1` -> `H3`), overuse of H1s, or empty parent headings containing only subheadings.

### 4.5 Decorative Emojis as Formatting
Prefixing headings or bullet items with themed emojis in professional, encyclopedic, or informational writing.

### 4.6 Unnecessary Mini-Tables
Dropping small 2- or 3-column summary or "Comparison" tables into prose where 2-3 sentences read faster and more naturally.

### 4.7 Curly vs. Straight Quotes Inconsistency
Mixing curly (`“ ”` `’`) and straight (`" '` `'`) quotes inside the same text. (Note: curly quotes alone are NOT proof of AI; Word, macOS, and typesetting styles produce them routinely.)

---

## 5. Chatbot Artifacts, Disclaimers, Citations, and Meta-Summaries

### 5.1 Collaborative Communication Leaks
- Preambles/outros: `Certainly!`, `Of course!`, `You're absolutely right!`, `Here is a...`, `I hope this helps`, `Would you like...`, `Let me know if...`, `more detailed breakdown`.
- Meta-outline sentences: `In this section, we will discuss...`, `Delete this section before submission`, hidden `<!-- editor instructions -->`.
- Customer-service/clerk tone in replies: claiming to have "carefully reviewed", apologizing for any inconvenience "may have caused", saying "If there are specific issues, please point them out and I will resolve them".

### 5.2 Hedging Disclaimers (By Era)
- **Mid-2026+ corrective framings (major current tell)**: `[claim] should be treated/presented as X rather than Y`, `does not by itself establish...`, `should be distinguished from...`, `should not be confused with...` (weaker alone).
- **2024-2025 source-availability disclaimers**: `based on available information`, `while specific details are limited/scarce/not widely documented in readily available sources`, `in the provided search results`, `maintains a low profile / keeps personal details private` followed by speculation (`likely...`).
- **2023-2024 didactic disclaimers**: `It is important to note that...`, `It is crucial to differentiate/remember...`, `...may vary`.
- **Legacy cutoffs and refusals**: `As of my last knowledge update...`, `As an AI language model...`.

### 5.3 Placeholders, Markup Bugs, and Citation Leaks
- **Placeholders**: `[Your Name]`, `[Insert link]`, `(If available)`, `2026-XX-XX`, `INSERT_SOURCE_URL`, `example.com/source1`.
- **Markup leaks**: Markdown syntax (`**bold**`, `### Heading`, `---`, triple backticks) inside non-Markdown targets; leaked internal tokens like `contentReference[oaicite:1]` or footnote back-arrows (`↩`).
- **Tracking parameters**: `?utm_source=chatgpt.com`, `utm_source=openai`, `utm_source=copilot.com`, `referrer=grok.com`.
- **Citation integrity smells**: multiple dead URLs (not even archived), invalid ISBN checksums, unresolvable DOIs or DOIs pointing to unrelated papers, book citations missing page numbers or citing pages that do not support the claim, unused reference definitions.

### 5.4 AI-Style Edit / Change Summaries (Relevant to PRs, Commits, Changelogs, Replies)
- **Canned compliance assurances**: stacking `refined`, `enhanced`, `streamlined`, `improved clarity, flow, and readability`, `neutral/encyclopedic tone`, `in compliance with guidelines`.
- **Procedural "preserved / avoided" statements**: humans rarely list what they *didn't* touch (`while preserving original meaning and technical details`, `retained existing structure`, `avoided promotional wording`).
- **Over-mentioning source quality**: `expanded with sourced/verified information`, `integrated independent secondary coverage`.
- **Excessive meta-detail**: enumerating exact template/parameter names or stating obvious intent (`Addressed reviewer feedback`).

---

## 6. Signs of Human Writing (What to Restore)

Empirical syntax traits more common in human informational writing than in LLM output:

1. **Simple `is` / `has` constructions**: `there is a`, `it has a`, `X is Y` (PT: `há`, `tem`, `é`).
2. **Plain everyday verbs over stiff/euphemistic ones**: `wrote` (not `authored`), `moved` (not `relocated`), `used` (not `utilized`), `tried` (not `attempted`), `died` (not `passed away`).
3. **Direct, earned claims**: concrete superlatives or definitive statements when factually true (`the first`, `the only`, `one of the fastest`).
4. **Natural qualifiers and unforced phrasing**: `very`, `perhaps`, `tends to`, occasional idiomatic wordiness (`as a result of`, `in order to`, `a part of`) rather than hyper-polished corporate compression.
5. **Specific, concrete detail**: exact dates, numbers, names, mechanisms, and trade-offs instead of blurry thematic summaries.
6. **Consistent authorial voice and explainable editorial choices**.

---

## 7. Caveats and Ineffective Indicators (Do NOT Over-Flag)

Never treat these as reliable AI tells, and never degrade good human writing by "fixing" them:

- **Perfect grammar**: many human writers and editors write cleanly.
- **Mixed formal/casual or "clinical + emotional" registers**: common among technical writers, younger writers, collaborative docs, and individual voices.
- **Formal, academic, or "fancy" prose in general**: only *specific* overused words in clusters correlate with LLMs, not elevated register as a whole.
- **"Bland" or "robotic" prose**: LLM output typically skews verbose and positive, not dry.
- **Isolated transition words**: occasional `Additionally` or `Consequently` is standard essay prose.
- **Unsourced text alone**: humans frequently omit citations; modern RAG chatbots frequently include them (accurate or not).
- **AI detector scores (GPTZero, Pangram, etc.)**: non-trivial error rates, brittle to edits, and unreliable as proof.
- **Human-LLM language convergence**: studies since 2024 show humans increasingly adopt some LLM phrasing in speech and writing, so style signals alone are never infallible proof.
