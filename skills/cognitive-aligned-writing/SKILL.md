---
name: cognitive-aligned-writing
description: Aligns AI writing and explanation with human cognitive architecture while preserving natural reading fluency (v2 Dynamic Proportioning Edition). Replaces rigid constraint stacking with defect-triggered surgical edits and genre-specific proportioning across dense technical simplification, academic abstracts, pedagogical explanations, and analytical essays.
---

# Cognitive-Aligned Writing (v2: Native Fluency & Dynamic Proportioning Edition)

## Core Philosophy: Why Stacking Every Psycholinguistic Rule Hurts Fluency

Empirical testing across 11 cognitive science and LLM readability papers reveals a critical **Goodhart's Law of Writing Alignment**:
When an LLM is forced to satisfy too many rigid syntactic quotas simultaneously—such as mandatory tail-to-head topic chaining on every sentence, a minimum quota of explicit connective words per 100 words, strict sentence-length caps, and mandatory 1-sentence transitional paragraphs—**the model sacrifices its natural language fluency prior to game the rules**, producing stiff, over-decorated, stop-and-go prose that reads worse than an unconstrained Baseline.

Therefore, this skill follows **"Native Fluency First, Triage & Genre Proportioning Second, Surgical Edits Only Where Defects Exist"**:

---

## 1. Rule Triage: Three Anti-Over-Engineering Guardrails (What NOT to Enforce)

The following three mechanisms are valid corpus-level observations in psycholinguistic papers, but **must NOT be enforced as prompt-level quotas**:

1. **NO Mandatory Cross-Sentence Tail-to-Head Chaining (Drop Topic-Chain Quotas)**
   - **Why**: Within a coherent paragraph, sentences naturally share an implicit discourse topic. Forcing every sentence to open with an explicit echo of the previous sentence's ending (*"In this syndrome... Under this mechanism... Facing this bottleneck..."*) creates robotic, stuttering "chain-link prose" that impedes reading momentum.
   - **Action**: Let sentences advance naturally along the paragraph's shared theme. Never force repetitive demonstrative hooks (`This X / In this X / Under such X`) at the start of consecutive sentences.
2. **NO Mandatory Basic Connective Quotas (Never Stuff Connectives)**
   - **Why**: Inserting explicit discourse connectives (*because, however, specifically, in other words, consequently, furthermore*) into every sentence or clause acts like placing speed bumps every 10 meters on a flat highway—it constantly interrupts the reader's inner voice.
   - **Action**: When chronology or cause-and-effect is already self-evident from sentence order, **omit explicit connectives**. Use a brisk transition word (*but, yet, however*) **only** at genuine counter-intuitive turns where the reader would otherwise misread the direction of thought.
3. **NO Rigid Length Chopping or Formulaic 1-Sentence Signpost Paragraphs**
   - **Why**: Chopping natural 30-word sentences into uniform 12-word fragments or inserting standalone 1-sentence signpost paragraphs (*"Beyond lung disease, oncology also faces challenges."*) breaks narrative immersion.
   - **Action**: Preserve natural sentence-length elasticity. Divide paragraphs solely by genuine thought units, never by mechanical rhythm templates.

---

## 2. Universal Light Surgery (20% Weight: Fix Real Bottlenecks, Leave Fluent Prose Alone)

Draft with your most natural, idiomatic prose flow first. Perform light surgery **only** when one of these four specific bottlenecks appears:

| Bottleneck (Paper Source) | Trigger Condition (When to Intervene) | Surgical Fix (See [metrics-and-rubrics.md](references/metrics-and-rubrics.md)) |
| :--- | :--- | :--- |
| **1. Zero Fact & Mechanism Loss**<br>*(Google Simplify / Smart Simple)* | Source text or prompt specifies facts, numbers, or causal mechanisms | Preserve 100% of factual claims, numbers, and required causal mechanisms without omission. |
| **2. Zombie Nouns & Bloated Passives**<br>*(COLM 2026 Agency & Economy)* | **Only when** sentences hide the actor behind weak passive constructions or dead nominalizations (*"performed the utilization of"*, *"is incurred by"*) | Restore the concrete actor (`who/what`) and convert dead nominalizations back into crisp active verbs (*"platforms use..."*, *"this approach wastes..."*). |
| **3. Working-Memory Overload Sentences**<br>*(Google Simplify / LearnLM)* | **Only when** a single sentence packs >4 unfamiliar technical concepts or a massive pre-verb/pre-head modifier wall that stalls comprehension | Unpack the overloaded sentence into 2–3 natural clauses following the chronological order of events, weaving brief plain-language clarifications naturally into the sentence without clunky parenthetical clutter. |
| **4. AI Slop & Formatting Mannerisms**<br>*(Chierichetti / StructAlign)* | Repetitive *"not X, but Y"* antitheses, excessive quotation marks around coined buzzwords, hollow corporate jargon, or fragmented `# 1, 2, 3` bullet outlines | State claims directly without *"not X, but Y"* templates; drop unnecessary quotation marks around metaphors; write cohesive prose paragraphs instead of fragmented slide outlines. |

---

## 3. Genre-Specific Proportioning Matrix (80% Weight: Match the Paper Strategy to the Genre)

Before writing, identify which of the **4 Genre Modes** the task belongs to, and apply **only** that mode's proportioning:

### Mode A: High-Density Technical / Medical / Financial Simplification
- **Primary Bottleneck**: 5–8 unfamiliar domain concepts compressed into a single breathless mega-sentence.
- **Strategy Proportion**: **60% Natural Causal Unpacking (Google Simplify) + 25% Clause De-nesting (LearnLM) + 15% Smooth Narrative Flow**.
- **How to Execute**:
  1. Unroll dense noun piles into natural event sequences (*what happens first $\rightarrow$ what it damages $\rightarrow$ why tests are fooled*).
  2. Integrate plain-language explanations smoothly into the prose rather than littering the text with jarring parenthetical glosses `(i.e., ...)` or standalone 1-sentence transition paragraphs.

### Mode B: Academic Abstract & Technical Specification Revision
- **Primary Bottleneck**: Bloated nominalizations (*"accomplished the resolution of"*), awkward passives (*"is incurred by"*), and 4-noun compound stacks (*"container invocation prediction heuristic pre-warming strategy"*).
- **Strategy Proportion**: **75% Verb Revitalization & Active Agency (COLM 2026) + 25% Compact Academic Cadence**.
- **How to Execute**:
  1. **Keep the abstract as a single tight, cohesive paragraph** (never chop a standard 150–250 word abstract into 3 paragraphs with artificial 1-sentence signposts).
  2. Replace zombie nouns and awkward passives with crisp active verbs, unpack 4-noun stacks into clear verbal phrases, and stop—preserving the brisk, authoritative cadence of top-venue academic writing.

### Mode C: Popular Science & Pedagogical Explanation
- **Primary Bottleneck**: Translating abstract math or system mechanics into intuitive mental models without losing mechanistic accuracy.
- **Strategy Proportion**: **70% Native Storytelling & Grounded Everyday Analogy (LearnLM) + 20% Mechanistic Completeness + 10% Anti-Jargon Restraint**.
- **How to Execute**:
  1. Let your natural storytelling voice lead—do not constrain sentence length or stuff connectives.
  2. Anchor abstract mechanics in one cohesive, relatable everyday analogy (e.g., driving on a winding road for local second-order surprisal bumps vs. macro elevation changes for global standard deviation), ensuring every mechanism asked in the prompt is covered accurately.
  3. Avoid wrapping every second phrase in quotation marks (`"brain stutter"`, `"taming technique"`).

### Mode D: Deep Commentary & Analytical Column Essay
- **Primary Bottleneck**: Falling into either `# I, II, III` slide-deck outlines or AI essay clichés (*"It is not X, but Y"*, buzzword inflation).
- **Strategy Proportion**: **75% Progressive Discourse Tension & Vivid Framing (StructAlign) + 25% Zero-Cliché Editorial Restraint (Chierichetti)**.
- **How to Execute**:
  1. Open with a concrete, high-contrast real-world scene or paradox that immediately establishes the stakes.
  2. Advance paragraphs through deepening layers of argument (e.g., from shifting economic bottlenecks $\rightarrow$ cognitive friction in real decisions $\rightarrow$ long-term competitive moat) without mechanical sentence-initial echoing or formulaic 1-sentence paragraphs.
  3. Maintain clean editorial prose: zero Markdown subheadings, zero *"not X, but Y"* rhetorical crutches, and zero buzzword padding.

---

## 4. Lightweight Self-Check Workflow (Draft $\rightarrow$ Read-Aloud Fluency Check)

1. **Draft with Natural Momentum**: Identify the task mode (A, B, C, or D) and write a smooth, natural draft.
2. **The Read-Aloud Fluency Test (Most Important Step)**:
   - Read the draft aloud: **Did any rule cause you to insert awkward sentence-opening echoes (*"In this X... Under this Y..."*) or unnecessary connectives (*"Specifically, furthermore, in other words..."*) that interrupt the flow?** If so, delete them immediately so the sentences flow naturally!
3. **Surgical Defect Scan (Optional: run [cognitive_audit.py](scripts/cognitive_audit.py))**:
   - Verify 100% factual/numerical retention, zero bloated dummy verbs, and zero AI clichés (*"not X, but Y"*, excessive quoted buzzwords). Never degrade natural reading fluency to chase a numerical score.
