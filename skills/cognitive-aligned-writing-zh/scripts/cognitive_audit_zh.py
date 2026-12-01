#!/usr/bin/env python3
"""
Chinese Cognitive-Aligned Writing Auditor (v2: Anti-Goodhart & Natural Fluency Edition).
Removes artificial topic-chain and connective-stuffing quotas; instead detects:
1. Over-decoration / mechanical sentence-initial chaining ("在这一X中 / 这种X" stutter)
2. Excessive connective interruption (too many explicit conjunctions breaking Chinese parataxis)
3. Real bottlenecks: >20-char pre-'的' modifier walls, >80-char overloaded mega-sentences,
   bloated dummy verbs (进行了/实现了/得到了), quotation-mark buzzword abuse, and AI clichés.
"""
import argparse
import json
import re
import sys
from pathlib import Path

SENT_SPLIT_RE = re.compile(r'[。！？!?]+')

# Over-chaining stutter patterns at sentence beginnings (v1 pathology detector)
OVER_CHAIN_PREFIX_RE = re.compile(
    r'^(?:在这一|在这种|在这股|在这套|在这层|在这类|面对这种|面对这一|顺着这一|顺着这条|沿着这一|受制于这种|经过这番|基于这一|凭借这一|针对这种|除了上述)'
)

# Explicit stiff connectives that interrupt flow when overused
EXPLICIT_CONNECTIVES = [
    "因为", "所以", "因此", "因而", "之所以", "由于",
    "然而", "但是", "不过", "相反", "反之",
    "换言之", "换句话说", "也就是说", "具体而言", "具体来说",
    "在此基础上", "与此同时", "进而", "从而", "由此可见", "综上所述"
]

# Bloated dummy verb constructions
DUMMY_VERB_PATTERNS = [
    (re.compile(r'(?:对|针对)[^，。；！？]{1,18}(?:进行|加以|予以)了?[^，。；！？]{1,8}'), "虚化万能动词 (对…进行/加以/予以)"),
    (re.compile(r'进行了[^，。；！？]{2,16}的(?:采用|提出|拆分|解耦|分析|研究|评估|设计|优化|构建)'), "欧化虚化动宾 (进行了…的X)"),
    (re.compile(r'实现了[^，。；！？]{2,20}的(?:提出|达成|消解|降低|缩减|突破)'), "欧化虚化动宾 (实现了…的X)"),
    (re.compile(r'得到了(?:有效|成功|全面|显著)?(?:达成|消解|缓解|解决|实现|提升|降低)'), "欧化被动虚化 (得到了…达成/消解)"),
    (re.compile(r'被[^，。；！？]{2,18}所(?:产生|采用|提出|达成|实现|引发)'), "欧化蹩脚被动 (被…所产生/采用)")
]

SLOP_PATTERNS = [
    (re.compile(r'不是[^，。；！？]{1,30}而是'), "不是…而是… (二元对立套话)"),
    (re.compile(r'不仅[^，。；！？]{1,25}更(?:是|在于)'), "不仅…更是… (递进套话)"),
    (re.compile(r'赋能|抓手|闭环|组合拳|底层逻辑|顶层设计|生态位|心智渗透'), "互联网八股黑话")
]

DE_MODIFIER_RE = re.compile(r'([^，。；！？：、“”‘’（）()\s]{21,})的')
QUOTED_TERM_RE = re.compile(r'[“「][^”」]{2,12}[”」]')


def audit_chinese_v2(text: str) -> dict:
    paragraphs = [p.strip() for p in re.split(r'\n\s*\n', text.strip()) if p.strip()]
    sentences = []
    for p in paragraphs:
        for s in SENT_SPLIT_RE.split(p):
            s_clean = s.strip()
            if s_clean:
                sentences.append(s_clean)

    total_chars = sum(len( re.sub(r'\s+', '', p) ) for p in paragraphs)
    if not sentences or total_chars == 0:
        return {"error": "Empty text"}

    sent_lengths = [len(s) for s in sentences]
    mean_sent_len = sum(sent_lengths) / len(sent_lengths)
    mega_sents_gt80 = [s for s in sentences if len(s) > 80]

    # 1. Detect v1 over-chaining stutter ("在这一X中 / 面对这种X")
    over_chain_hits = [s[:14] + "..." for s in sentences if OVER_CHAIN_PREFIX_RE.search(s)]
    over_chain_ratio = len(over_chain_hits) / len(sentences) * 100.0

    # 2. Detect excessive explicit connective density (interrupting Chinese parataxis)
    conn_count = 0
    for c in EXPLICIT_CONNECTIVES:
        conn_count += len(re.findall(re.escape(c), text))
    conn_per_100 = conn_count / total_chars * 100.0

    # 3. Detect extreme left-branching pre-'的' modifiers (>20 chars)
    extreme_de_hits = []
    for s in sentences:
        for m in DE_MODIFIER_RE.finditer(s):
            extreme_de_hits.append(m.group(0))

    # 4. Detect bloated dummy verbs & awkward translationese passives
    dummy_hits = []
    for pat, label in DUMMY_VERB_PATTERNS:
        for m in pat.finditer(text):
            dummy_hits.append(f"{label}: {m.group(0)}")

    # 5. Detect quotation-mark buzzword abuse & AI clichés
    quoted_terms = QUOTED_TERM_RE.findall(text)
    quoted_per_1k = len(quoted_terms) / total_chars * 1000.0

    slop_hits = []
    for pat, label in SLOP_PATTERNS:
        matches = pat.findall(text)
        if matches:
            slop_hits.append(f"{label} x{len(matches)}")

    # Generate actionable diagnostics focused on natural fluency
    warnings = []
    if over_chain_ratio > 15.0 or len(over_chain_hits) >= 3:
        warnings.append(
            f"[过度顶真预警] 发现 {len(over_chain_hits)} 处句首机械接龙 ({', '.join(over_chain_hits[:4])})，阻碍流利阅读！请删掉句首的'在这一X中/这种X'，直接顺着语意写。"
        )
    if conn_per_100 > 1.25:
        warnings.append(
            f"[连接词过密打断预警] 显式连接词密度高达 {conn_per_100:.2f}/百字（共 {conn_count} 处），过多打断了中文意合语流！请删去顺承句中多余的'因为/所以/具体而言/在此基础上/进而/换句话说'。"
        )
    if extreme_de_hits:
        warnings.append(
            f"[超长左分支定语预警] 发现 {len(extreme_de_hits)} 处超过 20 字的憋气'的'字长定语 ({', '.join(extreme_de_hits[:2])})，建议拆为顺承谓语分句。"
        )
    if mega_sents_gt80:
        warnings.append(
            f"[超长憋气句预警] 发现 {len(mega_sents_gt80)} 处超过 80 字的超长句，建议在自然逻辑气口处分句。"
        )
    if dummy_hits:
        warnings.append(
            f"[欧化虚化动词/被动预警] 发现 {len(dummy_hits)} 处伪学术虚化结构 ({'; '.join(dummy_hits[:3])})，请还原为鲜活主动动词。"
        )
    if quoted_per_1k > 8.0:
        warnings.append(
            f"[双引号造词过多预警] 全文使用了 {len(quoted_terms)} 处双引号词汇 ({quoted_per_1k:.1f}/千字)，请删去普通比喻词上的双引号。"
        )
    if slop_hits:
        warnings.append(
            f"[中式AI套话预警] 命中套话: {', '.join(slop_hits)}。"
        )

    return {
        "total_chars": total_chars,
        "num_paragraphs": len(paragraphs),
        "num_sentences": len(sentences),
        "mean_sentence_chars": round(mean_sent_len, 1),
        "mega_sentences_gt80_count": len(mega_sents_gt80),
        "over_chaining_stutter_count": len(over_chain_hits),
        "over_chaining_stutter_pct": round(over_chain_ratio, 1),
        "explicit_connective_per_100_chars": round(conn_per_100, 2),
        "extreme_de_modifier_gt20_count": len(extreme_de_hits),
        "dummy_verb_or_awkward_passive_count": len(dummy_hits),
        "quoted_terms_count": len(quoted_terms),
        "quoted_terms_per_1k": round(quoted_per_1k, 2),
        "slop_cliche_hits": slop_hits,
        "fluency_pass": len(warnings) == 0,
        "warnings": warnings
    }


def main():
    parser = argparse.ArgumentParser(description="Chinese Cognitive-Aligned Writing Auditor v2")
    parser.add_argument("file", nargs="?", help="Path to markdown/text file (reads stdin if omitted)")
    args = parser.parse_args()
    if args.file:
        text = Path(args.file).read_text(encoding="utf-8")
    else:
        text = sys.stdin.read()
    res = audit_chinese_v2(text)
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
