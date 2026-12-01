# Cognitive-Aligned Writing: Rule Triage, Proportioning & Surgical Guide (v2)

## 1. Rule Triage: Why Stacking All 11 Papers' Metrics Backfires

When corpus-level psycholinguistic correlations are turned into simultaneous prompt-level quotas, LLMs sacrifice natural sentence rhythm to game the rules (**Goodhart's Law**). The table below classifies the 11 papers' findings into **What to Discard at Prompt Level**, **What to Keep as Universal Light Guardrails (20%)**, and **What to Proportion by Genre (80%)**:

| Paper Dimension | Original Paper Finding | Why Prompt-Level Quotas Backfire (v1 Failure Mode) | v2 Triage & Final Implementation |
| :--- | :--- | :--- | :--- |
| **Given-to-New Topic Chaining**<br>*(Haviland & Clark 1974; COLM 2026)* | Sentences introducing unrelated subjects require extra bridging time | **[DISCARD QUOTA]** Forcing every sentence to echo the previous sentence's ending (*"In this X... Under this Y..."*) creates robotic, stuttering "chain-link prose" | **Removed topic-chain coverage quota.** Rely on natural paragraph-level thematic continuity; ban repetitive sentence-initial demonstrative echoing |
| **Discourse Connectives & Local UID**<br>*(UIDPO 2026; Scaling Paradox 2025)* | Large models drop transitions when over-compressing dense facts | **[DISCARD QUOTA]** Setting a minimum connective quota forces the model to stuff *because, however, specifically, in other words* into every sentence, interrupting reading flow | **Removed connective floor quota.** Omit explicit connectives when chronology/causality is clear from clause order; use a transition only at genuine counter-intuitive turns |
| **Macro-Rhythm & Global SD**<br>*(UIDPO 2026; StructAlign 2026)* | Uniformly dense walls of text fatigue readers | **[DISCARD TEMPLATE]** Enforcing paragraph length CV via formulaic 1-sentence signpost paragraphs (*"Beyond X, Y also faces challenges."*) breaks narrative immersion | **Removed 1-sentence transition paragraph template.** Divide paragraphs naturally by thought units |
| **Sentence & Clause Length Caps**<br>*(Google Simplify 2025; LearnLM 2025)* | 100-word/80-char mega-sentences overload working memory | **[RELAX TO ELASTIC RANGE]** Strict zero-tolerance caps chop natural compound sentences into breathless fragments | **Only split overloaded mega-sentences (>40 words / >80 CJK chars)** that pack >4 unfamiliar concepts |
| **Verb Revitalization & Active Agency**<br>*(COLM 2026 Agency & Economy)* | Bloated nominalizations (*"performed the utilization of"*) and weak passives obscure who does what | **[KEEP: DEFECT-TRIGGERED]** Replacing dead nominalizations/dummy verbs with crisp active verbs improves clarity without hurting fluency | Trigger only when zombie nouns, dummy verbs, or awkward passives appear |
| **Zero Fact Loss & Anti-Cliché Restraint**<br>*(Google Simplify; Chierichetti 2026)* | Preserve all facts/numbers; eliminate repetitive AI rhetorical crutches | **[KEEP: UNIVERSAL GUARDRAIL]** Zero negative side effects on fluency | 100% factual retention; eliminate *"not X, but Y"* loops, buzzword inflation, and excessive quoted coinages |

---

## 2. Genre-Specific Proportioning Matrix (80% Weight)

| Genre Mode | Primary Paper Engine | Strategy Proportioning | Key Do's & Don'ts |
| :--- | :--- | :--- | :--- |
| **Mode A: High-Density Technical / Medical / Financial Simplification** | Google Simplify (2025) + LearnLM Chunking (2025) | **60% Natural Event Unpacking + 25% De-nesting + 15% Smooth Transitions** | Unroll dense noun piles into chronological cause-and-effect clauses; weave brief plain-language clarifications smoothly into prose without parenthetical clutter or 1-sentence signpost paragraphs |
| **Mode B: Academic Abstract & Technical Spec Revision** | COLM 2026 (Agency & Economy) | **75% Verb Revitalization & De-nominalization + 25% Compact Academic Flow** | **Keep as a single tight paragraph**; convert zombie nouns/dummy verbs and awkward passives into active verbs; unpack 4-noun compound stacks |
| **Mode C: Popular Science & Pedagogical Explanation** | LearnLM Grounded Analogy + Smart Simple Fidelity | **70% Native Storytelling & Concrete Analogy + 20% Mechanism Completeness + 10% Anti-Jargon Restraint** | Let natural storytelling flow lead without sentence-length caps or stuffed connectives; use one unified analogy; avoid wrapping every second phrase in quotation marks |
| **Mode D: Deep Commentary & Analytical Column Essay** | AAAI 2026 StructAlign + Chierichetti Anti-Homogenization | **75% Progressive Discourse Argument + 25% Zero-Cliché Editorial Restraint** | Open with a vivid concrete scene/paradox; advance paragraphs through deepening conceptual layers without `# I, II, III` slide headers, *"not X, but Y"* clichés, or mechanical sentence-initial echoing |
