#!/usr/bin/env python3
"""
Cognitive-Aligned Writing Auditor (v2: Anti-Goodhart & Natural Fluency Edition).
Removes artificial tail-to-head topic chaining quotas and connective stuffing quotas.
Flags over-chaining stutter, excessive connective interruption, bloated zombie nouns/passives,
ultra-long overloaded sentences, and AI clichés.
"""
import argparse
import json
import re
import sys
from pathlib import Path

SENT_SPLIT_RE = re.compile(r'[.!?。！？]+')

EN_OVER_CHAIN_RE = re.compile(
    r'^(?:In this |Under this |Facing this |Through this |Based on this |From this |Within this |Given this |Along this )',
    re.IGNORECASE
)
ZH_OVER_CHAIN_RE = re.compile(
    r'^(?:在这一|在这种|在这股|在这套|在这层|在这类|面对这种|面对这一|顺着这一|顺着这条|沿着这一|受制于这种|经过这番|基于这一|凭借这一|针对这种|除了上述)'
)

EN_CONNECTIVES = [
    "because", "therefore", "however", "consequently", "furthermore",
    "moreover", "nevertheless", "specifically", "in other words", "as a result"
]
ZH_CONNECTIVES = [
    "因为", "所以", "因此", "因而", "之所以", "由于",
    "然而", "但是", "不过", "相反", "反之",
    "换言之", "换句话说", "也就是说", "具体而言", "具体来说",
    "在此基础上", "与此同时", "进而", "从而", "由此可见", "综上所述"
]

EN_ZOMBIE_PATTERNS = [
    re.compile(r'\b(?:performed|accomplished|conducted|executed)\s+the\s+\w+tion\s+of\b', re.IGNORECASE),
    re.compile(r'\b(?:is|are|was|were)\s+(?:incurred|achieved|accomplished|performed|utilized)\s+by\b', re.IGNORECASE)
]

SLOP_PATTERNS = [
    (re.compile(r'不是[^，。；！？]{1,30}而是'), "不是…而是… (binary antithesis cliché)"),
    (re.compile(r'\bnot\s+only\b[^.!?]{1,40}\bbut\s+also\b', re.IGNORECASE), "not only... but also cliché"),
    (re.compile(r'\b(?:delve into|testament to|rich tapestry|it is not about)\b', re.IGNORECASE), "English AI slop tell"),
    (re.compile(r'赋能|抓手|闭环|组合拳|底层逻辑|顶层设计'), "Chinese corporate buzzword")
]


def audit_text_v2(text: str) -> dict:
    paragraphs = [p.strip() for p in re.split(r'\n\s*\n', text.strip()) if p.strip()]
    sentences = [s.strip() for p in paragraphs for s in SENT_SPLIT_RE.split(p) if s.strip()]
    if not sentences:
        return {"error": "Empty text"}

    cjk_chars = len(re.findall(r'[\u4e00-\u9fff]', text))
    is_zh = cjk_chars > len(text) * 0.25

    over_chain_count = 0
    for s in sentences:
        if (ZH_OVER_CHAIN_RE if is_zh else EN_OVER_CHAIN_RE).search(s):
            over_chain_count += 1
    over_chain_pct = over_chain_count / len(sentences) * 100.0

    if is_zh:
        total_units = sum(len(re.sub(r'\s+', '', p)) for p in paragraphs)
        conn_count = sum(len(re.findall(re.escape(c), text)) for c in ZH_CONNECTIVES)
        conn_density = conn_count / max(1, total_units) * 100.0
        mega_sents = [s for s in sentences if len(s) > 80]
    else:
        words = re.findall(r'\b\w+\b', text)
        total_units = len(words)
        conn_count = sum(len(re.findall(r'\b' + re.escape(c) + r'\b', text, re.IGNORECASE)) for c in EN_CONNECTIVES)
        conn_density = conn_count / max(1, total_units) * 100.0
        mega_sents = [s for s in sentences if len(re.findall(r'\b\w+\b', s)) > 40]

    slop_hits = []
    for pat, label in SLOP_PATTERNS:
        m = pat.findall(text)
        if m:
            slop_hits.append(f"{label} x{len(m)}")

    zombie_hits = sum(len(p.findall(text)) for p in EN_ZOMBIE_PATTERNS)

    warnings = []
    if over_chain_pct > 15.0 or over_chain_count >= 3:
        warnings.append(f"Over-chaining stutter ({over_chain_count} sentences start with mechanical anaphoric hooks). Let sentences flow naturally without forced tail-to-head echoing.")
    if (is_zh and conn_density > 1.25) or (not is_zh and conn_density > 3.5):
        warnings.append(f"Excessive explicit connectives ({conn_density:.2f} per 100 units). Omit redundant connectives where causal flow is already clear.")
    if mega_sents:
        warnings.append(f"Found {len(mega_sents)} overloaded mega-sentences. Split at natural thought boundaries.")
    if zombie_hits:
        warnings.append(f"Found {zombie_hits} bloated nominalization/passive constructions.")
    if slop_hits:
        warnings.append(f"AI clichés detected: {', '.join(slop_hits)}")

    return {
        "language_mode": "zh" if is_zh else "en",
        "num_paragraphs": len(paragraphs),
        "num_sentences": len(sentences),
        "over_chaining_stutter_count": over_chain_count,
        "over_chaining_stutter_pct": round(over_chain_pct, 1),
        "explicit_connective_per_100_units": round(conn_density, 2),
        "overloaded_mega_sentences_count": len(mega_sents),
        "slop_cliche_hits": slop_hits,
        "fluency_pass": len(warnings) == 0,
        "warnings": warnings
    }


def main():
    parser = argparse.ArgumentParser(description="Cognitive-Aligned Writing Auditor v2")
    parser.add_argument("file", nargs="?", help="Path to markdown/text file")
    args = parser.parse_args()
    text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    print(json.dumps(audit_text_v2(text), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
