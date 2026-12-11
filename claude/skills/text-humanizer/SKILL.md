---
name: text-humanizer
disable-model-invocation: true
description: Rewrite or audit AI-generated prose so it reads like natural, grounded human writing, based on Wikipedia's Signs of AI writing taxonomy (content inflation, superficial participle analysis, vague associations, negative parallelisms, AI vocabulary across 2023-2026 models, rule-of-three padding, copula avoidance, formatting and punctuation tells, and chatbot disclaimers or artifacts). Use whenever the user asks to humanize text, remove AI tone, make copy sound more natural, polish an LLM draft, or check whether a text reads like AI; PT - "humaniza esse texto", "tira a cara de IA", "deixa mais natural", "reescreve sem parecer ChatGPT", "parece escrito por IA?". Not for reviewing code diffs (diff-review), UI/UX reviews (web-design-guidelines), or claiming guaranteed AI-detector evasion.
argument-hint: "[text, file path, or mode: rewrite|audit]"
license: LICENSE
metadata:
  short-description: Humanize AI-generated prose and audit AI writing tells
  source: Adapted from Wikipedia:Signs of AI writing and Wikipedia:Signs of AI writing/Style (CC BY-SA 4.0, retrieved 2026-12-11)
---

# Text Humanizer

Turn AI-sounding prose into clear, natural human writing, or audit a draft for AI writing patterns with honest caveats.

## Why AI Text Sounds Like AI

LLMs predict high-probability continuations and are tuned with RLHF toward broadly palatable prose. The result is statistical **regression to the mean**: specific, unusual, verifiable details get smoothed away and replaced by generic, inflated commentary that could describe almost any subject.

Humanizing is **not** synonym swapping or injecting fake errors. It means removing synthetic padding, restoring plain syntax and varied rhythm, keeping formatting proportionate to the genre, and grounding every sentence in actual facts.

## 1. Establish Scope, Mode, Language, and Register

Identify four things from the request (infer from context when obvious; ask only if genuinely ambiguous):

1. **Input**: pasted text, a file path, or selected sections. Never edit files on disk unless the user asked to modify a file.
2. **Mode**:
   - **Rewrite** (default): diagnose the tells present, rewrite the text cleanly, and optionally note the key shifts.
   - **Audit** (when the user asks whether a text reads like AI, asks for a diagnosis, or asks not to edit): list concrete evidence-backed tells with caveats and targeted suggestions.
   - **Light polish vs. Deep rewrite**: preserve the author's structure and phrasing when asked for a light touch; restructure bloated prose and bullet walls when asked for a full humanization.
3. **Language**: match the input language (including PT-BR or English variants) unless the user requests translation.
4. **Genre and register**: calibrate edits to the medium (narrative/editorial, email/message, technical docs/README, report/proposal, academic/encyclopedic, marketing copy, or commit/PR/edit summary). Formatting that is a tell in an essay (bullets, bold lead-ins, tables) is often appropriate in technical docs.

## 2. Load Reference Guides

Read the bundled references on demand rather than relying on memory:

- Read [references/ai-writing-tells.md](references/ai-writing-tells.md) for the complete 2023-2026 catalog of AI writing signs (content, language/syntax, style/formatting, chatbot leaks/citations), human-writing syntax signals, and ineffective indicators to avoid over-flagging. Always read it for audits and substantial rewrites.
- Read [references/rewrite-patterns.md](references/rewrite-patterns.md) for English and PT-BR before/after rewrite transformations, the PT-BR AI calque watchlist, and the genre calibration matrix. Read it whenever rewriting prose or calibrating formatting to a specific genre.

## 3. Five-Pass Editing Workflow

Apply these five passes in order. Skip passes that do not apply to the input.

### Pass 1: Strip Chatbot Artifacts, Disclaimers, and Leaks

Remove or flag non-content leakage before touching style:

- **Conversational leakage**: preambles, sign-offs, and meta-instructions ("Certainly!", "Here is...", "I hope this helps", "Would you like...", "In this section, we will discuss...", hidden editor-advice comments, customer-service apologies).
- **Hedging and corrective disclaimers**:
  - 2026+ corrective framings: "should be treated as X rather than Y", "does not by itself establish...", "should be distinguished from...".
  - Source-gap padding: "based on available information", "while specific details are limited/not widely documented...", "in the provided search results".
  - Didactic filler: "It is important to note that...", "It is crucial to remember...".
  - Cutoff or refusal leftovers: "As of my last knowledge update...", "As an AI language model...".
- **Placeholders and markup leaks**: bracketed blanks (`[Year]`, `[Your Name]`), dummy dates (`2026-XX-XX`), dummy URLs (`example.com/source1`, `INSERT_SOURCE_URL`), stray Markdown in plain/wiki text, leaked citation tokens (`contentReference[oaicite:...]`, footnote return arrows), and AI tracking parameters (`utm_source=chatgpt.com`, `utm_source=openai`, `utm_source=copilot.com`, `referrer=grok.com`).
- **Citation and factual red flags**: if links look broken, book citations lack page numbers where needed, or claims appear unsupported, flag them for the author instead of polishing over them.

### Pass 2: Cut Content and Rhetorical Inflation

Strip statements that inflate importance without adding information:

- **Grandiosity and legacy puffery**: "stands as a testament", "pivotal moment", "broader landscape", "reflects a wider trend", "indelible mark", "contributes to the broader history" (including hedged versions like "Though limited, it reflects...").
- **Fake "broader debate" framing**: "has sparked/shaped discussions/debates about X, Y, and Z".
- **Superficial trailing analysis**: cut or rewrite trailing present-participle (`-ing`) / PT gerund clauses tacked onto factual sentences ("...highlighting its significance", "...fostering community", "...destacando a importância de...", "...refletindo o compromisso com...").
- **Vague associations**: replace "associated with", "in connection with", "linked to" ("associado a", "em conexão com") with the concrete verb or role when the source states it.
- **Over-attribution and primary-source stiffness**: replace repetitive "records/filings/the article identified X as..." or "featured in regional and national media outlets" with direct factual statements; cut cliché "maintains an active digital/social media presence".
- **Weasel authorities and overgeneralization**: replace "experts argue", "observers note", "several sources" (when only one exists), or misleading "such as" before exhaustive lists with specific attribution or plain statements.
- **Template outlines and promotional fluff**: dismantle rigid "Despite its [strengths], X faces several challenges... Despite these challenges, [upbeat outlook]" blocks, generic "Awards and recognition" / "Challenges and future prospects" scaffolding, travel-brochure puffery ("nestled", "vibrant", "rich tapestry", "boasts"), and school-essay "In summary / In conclusion" wraps.

### Pass 3: Restore Natural Syntax, Lexicon, and Rhythm

Fix linguistic patterns without sterilizing the prose:

- **Restore plain copulatives and verbs**: prefer `is`, `are`, `has`, `was` over `serves as`, `stands as`, `functions as`, `represents`, `boasts`, `features`, `offers`, `holds the distinction of`. Prefer plain verbs (`wrote`, `used`, `moved`, `tried`, `died`) over stiff synonyms (`authored`, `utilized`, `relocated`, `attempted`, `passed away`).
- **Reduce AI-vocabulary density**: target co-occurring buzzwords from the 2023-2026 wordlists (`delve`, `crucial`, `pivotal`, `underscore`, `highlight`, `showcase`, `foster`, `enhance`, `bolster`, `intricate`, `interplay`, `tapestry`, `landscape`, `meticulously`, `robust`, `multifaceted`, `leverage`, `quietly`, `steady`, `universally`, `deep dive`, sentence-initial `Additionally`, and their PT-BR calques) when used figuratively or in clusters. Keep literal or domain-accurate uses.
- **Break compulsive negative parallelisms**: rewrite unnecessary "not just X, but also Y", "not X, but Y", "no X, no Y, just Z", and "Y rather than X" reframings into direct assertions. Keep contrast only when correcting a real misconception.
- **Break compulsive Rule of Three**: stop forcing every list or modifier into triads; keep the exact number of items the content warrants (1, 2, or 4+).
- **Fix awkward leads and strained synonym cycling**: avoid "X refers to..." for concrete subjects; allow natural repetition of key nouns instead of awkward "elegant variation" synonym chains.
- **Balance sentence length and punctuation**: vary short and longer sentences naturally. Avoid **both** em-dash spam (`—` used as a punchy crutch, especially spaced) **and** the late-2026 overcorrection of monotonous 8-20 word sentences using only periods and commas.

### Pass 4: Normalize Style and Formatting to the Genre

- Unwind `**Bold Label:** description` bullet lists into normal paragraphs when the genre is narrative or expository prose. Keep lists where scannability genuinely helps (procedures, specs, checklists).
- Remove mechanical mid-sentence boldface that mimics slide-deck takeaways.
- Remove decorative emojis prefixed to headings or list items unless the format explicitly calls for them (e.g., casual social copy).
- Use sentence case for headings when appropriate (standard in PT-BR and encyclopedic prose) and keep heading hierarchy clean (no skipped levels or empty wrapper headings).
- Replace small gratuitous summary tables with 1-3 clear sentences when prose communicates faster.
- Normalize quotation marks and apostrophes consistently (`"..."` vs. curly quotes) to match the target medium.

### Pass 5: Voice Check and Anti-Overcorrection Guard

Read the rewritten draft aloud mentally and verify:

- Does it sound like a specific, competent human writing for this exact reader?
- Did every factual claim, number, date, quote, technical term, and identifier survive intact?
- Did we avoid **false-positive overcorrection**? Clean grammar, precise formal or academic vocabulary, mixed clinical/casual technical voice, and isolated transition words are **not** AI tells. Never inject fake typos, artificial slang, or clumsy errors to seem human.

## 4. Integrity and Scope Guardrails

- **Never fabricate specifics**: when cutting vague fluff ("reflects broader trends", "studies show"), do not invent statistics, names, dates, or citations to fill the hole. Either tighten around existing facts or flag the missing detail for the author.
- **Never promise detector evasion**: AI detection tools (such as GPTZero or Pangram) have significant false-positive and false-negative rates and are unreliable judges. Optimize for clarity, specificity, and natural voice, not detector scores.
- **Preserve quoted and technical material**: keep direct quotations, code blocks, CLI commands, API names, and exact metrics verbatim.
- **Respect file boundaries**: edit files only when the user asks to edit them; otherwise output the result directly.

## 5. Output Format

### Rewrite Mode

1. **Rewritten text**: clean, standalone, ready to paste (zero chatbot framing inside the output).
2. **Key edits** (optional, 3-5 terse bullets; omit if the user asked for only the final text). State concrete changes directly (e.g., "Cut three trailing gerund clauses", "Turned the bulleted summary back into two paragraphs"). Never write AI-style meta-summaries ("Refined clarity, flow, and tone while preserving original meaning and technical details").
3. **Flags for the author**: include **only** if placeholders, suspicious/unverified citations, tracking URLs, or factual gaps need human input.

### Audit Mode

1. **Summary judgment**: calibrate confidence honestly (strong cluster of tells, mixed signals, or weak/inconclusive). Never report fabricated AI percentages.
2. **Evidence table or grouped findings**: quote the exact passage, name the pattern, and explain briefly why it reads as AI-typical in context.
3. **Non-tells / caveats**: explicitly note elements that may look "polished" (good grammar, formal register, technical terms) but are not reliable AI signals.
4. **Priority fixes**: the 3-5 highest-leverage changes to make the text more concrete and natural.

## 6. Self-Check Before Sending

Before returning your response, inspect **both** your rewritten text and your own commentary:

- No residual chatbot filler, "In conclusion", or "It is important to note".
- No sneaking back into "not just X, but Y", "Y rather than X", trailing `-ing`/gerund glosses, or triad padding.
- No em-dash overload and no robotic 10-word comma-period monotony.
- Your own change notes (if included) read like a concise human editor, not an AI edit summary.
