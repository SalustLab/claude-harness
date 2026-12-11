# Rewrite Patterns, PT-BR Watchlist, and Genre Calibration

Concrete before/after transformations for humanizing English and Brazilian Portuguese (PT-BR) text, plus genre rules so legitimate formatting is preserved.

---

## 1. Before / After Rewrite Transformations

### 1.1 Significance & Legacy Inflation -> Concrete Fact
- **EN Before**: Founded in 2019, the clinic marks a pivotal moment in regional telehealth, underscoring a broader shift toward accessible care and leaving an enduring mark on rural communities.
- **EN After**: Founded in 2019, the clinic provides telehealth consultations to 14 rural municipalities. *(If the exact number is not in the input, cut the unsupported claim: "The clinic opened in 2019 to offer telehealth consultations in rural areas.")*
- **PT Before**: Lançado em 2022, o sistema representa um marco transformador na logística urbana, refletindo uma tendência mais ampla de digitalização e consolidando seu papel como peça-chave do setor.
- **PT After**: Lançado em 2022, o sistema automatizou o roteamento de entregas urbanas.

### 1.2 Trailing Participle / Gerund Analysis -> Direct Result or Cut
- **EN Before**: The team migrated the database to PostgreSQL in March, highlighting its commitment to reliability and fostering a more scalable infrastructure for future growth.
- **EN After**: The team migrated the database to PostgreSQL in March to improve reliability and handle higher traffic.
- **PT Before**: A prefeitura reformou três postos de saúde em 2025, destacando seu compromisso com a população local e contribuindo para o fortalecimento da atenção básica.
- **PT After**: Em 2025, a prefeitura reformou três postos de saúde para ampliar o atendimento básico.

### 1.3 Copula Avoidance -> Simple `is` / `are` / `has` (`é` / `tem`)
- **EN Before**: The library serves as the main hub for municipal archives and boasts three reading rooms, while featuring a dedicated digitization lab.
- **EN After**: The library is the main municipal archive. It has three reading rooms and a digitization lab.
- **PT Before**: O aplicativo atua como uma ferramenta de controle financeiro e conta com relatórios mensais, além de oferecer alertas de vencimento.
- **PT After**: O aplicativo é uma ferramenta de controle financeiro com relatórios mensais e alertas de vencimento.

### 1.4 Vague Association -> Direct Relationship
- **EN Before**: From 2018 to 2022, Carla Mendes was associated with backend engineering initiatives in connection with PagamentoX's checkout platform.
- **EN After**: From 2018 to 2022, Carla Mendes worked as a backend engineer on PagamentoX's checkout platform.
- **PT Before**: Entre 2018 e 2022, Carla Mendes esteve associada a projetos ligados à plataforma de pagamentos da EmpresaX.
- **PT After**: Entre 2018 e 2022, Carla Mendes trabalhou na plataforma de pagamentos da EmpresaX. *(Only use a more specific role like "liderou" if the input states it.)*

### 1.5 Negative Parallelisms (All Three Variants) -> Direct Assertion
- **EN Before (Not just X, but Y)**: Good documentation isn't just a nice-to-have — it's the backbone of onboarding. It's not about writing more words; it's about removing friction.
- **EN After**: Good documentation makes onboarding faster because it removes friction early.
- **EN Before (Y rather than X)**: The tool acts as an adapter for existing linters rather than a replacement for your build pipeline.
- **EN After**: The tool wraps existing linters inside your current build pipeline.
- **PT Before**: Essa mudança não é apenas estética — é estrutural. Em vez de simplesmente acelerar consultas, ela prioriza previsibilidade em vez de ganhos pontuais.
- **PT After**: A mudança altera a estrutura das consultas para torná-las mais previsíveis, não apenas mais rápidas. *(Notice contrast is kept only where it carries real meaning, and collapsed into one natural clause.)*

### 1.6 Rule of Three Padding -> Exact Real Items
- **EN Before**: The update improves speed, reliability, and overall user satisfaction while making workflows simpler, cleaner, and more intuitive.
- **EN After**: The update cuts page load time and simplifies the checkout form. *(Keep only claims backed by the input.)*
- **PT Before**: A ferramenta oferece agilidade, segurança e escalabilidade para equipes modernas, dinâmicas e inovadoras.
- **PT After**: A ferramenta torna o processo mais rápido e seguro para equipes distribuídas.

### 1.7 Stilted Source Identification -> Direct Attribution
- **EN Before**: Public corporate filings identify Rocha as a co-founder of SolarSul. An article in *Valor Econômico* also identified him as the company's chief engineer and reported on its 2024 expansion.
- **EN After**: Rocha co-founded SolarSul and worked as its chief engineer during the company's 2024 expansion, according to *Valor Econômico* and corporate filings.
- **PT Before**: O relatório anual identifica a diretoria como responsável pelo plano, e a imprensa local descreveu o projeto como uma iniciativa piloto.
- **PT After**: Segundo o relatório anual, a diretoria conduziu o projeto piloto.

### 1.8 2026 Hedging / Corrective Disclaimers -> Plain Scope Statement
- **EN Before**: While specific adoption figures are not widely documented in available sources, these projections should be treated as preliminary estimates rather than validated financial outcomes. It does not by itself establish market dominance.
- **EN After**: Adoption numbers are not public yet, and these figures are early estimates.
- **PT Before**: Embora detalhes específicos não estejam amplamente documentados nas fontes disponíveis, esses números devem ser tratados como estimativas preliminares em vez de resultados consolidados.
- **PT After**: Esses números são estimativas preliminares; os dados fechados ainda não foram publicados.

### 1.9 Inline-Header Bullet Wall -> Cohesive Prose (For Narrative Genres)
- **EN Before**:
  - **Performance Gains:** Latency dropped by 35% after moving cache lookups in-memory.
  - **Operational Simplicity:** Removing the external cache cluster eliminated two weekly alerts.
  - **Cost Reduction:** Monthly infrastructure spending fell by $400.
- **EN After**: Moving cache lookups in-memory cut latency by 35% and let us retire the external cache cluster. That removed two recurring weekly alerts and saved $400 a month.

### 1.10 Punctuation Pendulum (Em-Dash Spam vs. 2026 Choppy Monotony)
- **Em-dash spam**: We shipped the fix — not as a band-aid — but to solve the root cause — and customers noticed immediately.
- **2026 choppy monotony**: We shipped the fix on Tuesday. It solved the root cause. Customers noticed the difference. Latency dropped right away. Support tickets went down too.
- **Balanced human rhythm**: We shipped the fix on Tuesday to address the root cause rather than patch around it. Latency dropped right away, and support tickets fell over the next few days.

### 1.11 AI-Style Change Summary -> Human Summary
- **Before (AI tell)**: Refined the article for clarity, flow, and natural tone while preserving original meaning, factual accuracy, and technical details; removed promotional wording and ensured consistent formatting.
- **After (Human)**: Cut inflated phrasing ("pivotal", "broader landscape"), merged the bulleted takeaways into two paragraphs, and replaced three trailing gerund clauses with direct sentences.

---

## 2. PT-BR AI Calque Watchlist

When LLMs write or translate into Brazilian Portuguese, watch for clusters of these calques:

| Category | PT-BR AI Tell | Natural Alternative |
| :--- | :--- | :--- |
| Sentence openers | `Adicionalmente,`, `Notavelmente,`, `Consequentemente,` (stacked) | `Além disso` (sparingly), `Também`, or start directly with the subject |
| Significance puffery | `desempenha um papel crucial/fundamental`, `serve como um testemunho`, `cenário em constante evolução`, `marca indelével`, `panorama`, `tapeçaria` | State the concrete effect, date, or role directly |
| Copula avoidance | `atua como`, `serve como`, `funciona como`, `conta com`, `ostenta`, `posiciona-se como` | `é`, `foi`, `tem`, `usa`, `oferece` (when literal) |
| Trailing gerunds | `...destacando a importância de`, `...refletindo o compromisso`, `...fomentando a inovação`, `...garantindo uma experiência` | End the sentence, or use a concrete cause/purpose (`para...`, `porque...`) |
| Buzzword verbs/adjs | `mergulhar fundo`, `alavancar`, `fomentar`, `aprimorar` (overused), `robusto`, `multifacetado`, `intrincado`, `vibrante`, `silenciosamente`, `inequivocamente` | `analisar`, `usar`, `incentivar`, `melhorar`, `sólido`, `variado`, `complexo`, `ativo` |
| Negative parallelism | `não apenas X, mas também Y`, `não se trata de X, mas de Y`, `em vez de apenas X, Y` | Direct assertion of Y (keep contrast only if genuinely surprising) |
| Didactic/hedging | `É importante notar/ressaltar que`, `Vale destacar que`, `deve ser entendido como X em vez de Y`, `com base nas informações disponíveis` | Delete the preamble and state the point plainly |
| Headings & style | Title Case em Português (`Impacto Da Tecnologia Na Educação`), negrito em cada substantivo, emojis em todo tópico | Sentence case (`Impacto da tecnologia na educação`), negrito só quando necessário |

---

## 3. Genre Calibration Matrix

Never apply Wikipedia article rules blindly to every medium. Calibrate formatting and tone by genre:

| Genre | Voice & Rhythm | Lists & Bold Lead-Ins | Emojis / Punctuation | Watch Out For |
| :--- | :--- | :--- | :--- | :--- |
| **Articles, essays, blog posts** | Clear authorial stance, varied cadence, concrete examples | Prefer flowing paragraphs; unwind mechanical `**Label:**` bullet walls | No decorative heading emojis; natural punctuation variety | Legacy puffery, trailing `-ing`/gerunds, "In conclusion" wraps, negative parallelisms |
| **Emails & team messages** | Direct, brief, human warmth without clerk stiffness | Short plain bullets OK for 3+ action items; avoid bold lead-ins per bullet | Keep user's natural level; strip robotic politeness | "I hope this message finds you well", customer-service apologies, Rule of Three padding |
| **Technical docs & READMEs** | Crisp, literal, unambiguous, active voice | Lists, bold labels, code blocks, and comparison tables are **often appropriate** | Straight quotes; clean heading hierarchy; sentence case preferred | Marketing buzzwords (`robust`, `seamless`, `leverage`), vague "enhances workflows", AI boilerplate intros |
| **Academic & encyclopedic prose** | Neutral, verifiable, plain verbs, direct attribution | Prose over lists; avoid mini-tables that restate simple sentences | Consistent quotes; no emojis; sentence case | `AIIDENTIFY` ("records identify X as"), weasel authorities, 2026 hedging disclaimers, unsupported synthesis |
| **Business reports & proposals** | Grounded in numbers, trade-offs, and decisions | Structured headings and concise bullets OK; kill empty executive fluff | No emoji headings; avoid em-dash drama | "Despite these challenges...", `evolving landscape`, `key strategic pillar`, `fostering alignment` |
| **Marketing & landing copy** | Specific benefits, concrete proof, natural rhythm | Scannable layout OK; keep headings crisp | Occasional intentional style choices OK | Generic brochure clichés (`vibrant`, `game-changing`, `elevate`, `unlock`, `not just a tool — a partner`) |
| **PRs, commits & edit summaries** | Terse, factual, states *what changed and why* | Short bullets only for multi-part changes | Plain text / Markdown | "Refined clarity and flow while preserving meaning", listing untouched items, compliance assurances |
