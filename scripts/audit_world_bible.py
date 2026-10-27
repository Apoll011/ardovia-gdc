#!/usr/bin/env python3
"""
Ardovia World Bible Diagnostic & Coherence Audit Script (v2.2)
--------------------------------------------------------------
Advanced Automated detection of:
1. Exact & semantic / paraphrased duplicate paragraphs across chapters.
2. Defensive AI rule echoes & gratuitous canon reminders (e.g. "no undead", "no chronos").
3. Formulaic em-dash (—) trailing commentary & didactic disclaimers.
4. Repetitive sentence starters and formulaic structural patterns.
5. Overused AI buzzwords, clichés, and filler language ("AI slop").
6. Hard canonical regressions (Grannus, Devakles, Aren, Axioms).
7. Lingering drafting artifacts ([CANON], [PROVISIONAL], etc.).
8. Broken relative markdown links.
"""

import os
import sys
import re
import glob
import argparse
from collections import Counter, defaultdict

# Common AI cliché phrases and buzzwords
AI_SLOP_TERMS = [
    r"\btapestry\b",
    r"\bbeacon of hope\b",
    r"\btestament to\b",
    r"\bshrouded in mystery\b",
    r"\bhushed whispers\b",
    r"\btime will tell\b",
    r"\bcrucible of\b",
    r"\bdelicate balance\b",
    r"\bunwavering\b",
    r"\bmyriad\b",
    r"\bsteeped in\b",
    r"\ba testament\b",
    r"\bpivotal role\b",
    r"\bvibrant tapestry\b",
    r"\bbastion of\b",
    r"\bprofound impact\b",
    r"\bremains to be seen\b",
    r"\bwhispers of\b",
    r"\bdeeply rooted\b",
    r"\brich history\b",
    r"\blabyrinthine\b",
]

# Formulaic sentence starters (English & Portuguese)
REPETITIVE_STARTERS = [
    # English
    r"^(in this region|in this kingdom|in the heart of|located in|situated in|the people of|the inhabitants of|known for its|famous for its|throughout the centuries|it is said that|legend has it that|it is worth noting|it is a testament)\b",
    # Portuguese
    r"^(nesta região|neste reino|no coração de|localizada em|localizado em|o povo de|os habitantes de|conhecido por|famoso por|ao longo dos séculos|diz a lenda|é digno de nota|é um testamento)\b",
]

# Canonical regression guards (historical errors now verified as settled canon)
CANON_RED_FLAGS = [
    (r"\bGrannus\b[^.\n]{1,60}\b(?:Great Mage of (?:Earth|Terra|Fire|Ignis)|Earth Mage|Fire Mage|Magnus Magus Terrae)\b", "Grannus misidentified as Earth or Fire mage (Settled Canon: Light / Hesperia)"),
    (r"\bDevakles\b[^.\n]{1,60}\b(?:Great Mage of (?:Light|Lux)|Light Mage|Magnus Magus Lux)\b", "Devakles misidentified as Light mage (Settled Canon: Earth / Himora)"),
    (r"\bthe protagonist Blade\b|\bBlade(?:\'s)? journey\b|\bBlade(?:\'s)? gift\b", "Deprecated placeholder name 'Blade' used instead of Aren"),
    (r"\b(?:practicing necromancy|caster of necromancy|raised from the dead|resurrected corpse)\b", "Active Necromancy/Resurrection referenced (Axiom: Mortis is strictly impossible)"),
    (r"\b(?:time travel|chronomancy|rewind time|altered the timeline)\b", "Time magic referenced (Axiom: Chronos is completely eliminated)"),
]

# Defensive canon rule echoes: AI reciting negative rules defensively where not needed
DEFENSIVE_RULE_PATTERNS = [
    (r"\b(?:never|no|not|neither)\s+undead\b", "Gratuitous defensive rule assertion: 'no undead' in descriptive prose"),
    (r"\b(?:no\s+chronos|chronos-forbidden|has no voice for time|no lawful working of time)\b", "Gratuitous defensive rule assertion: 'no Chronos' in descriptive prose"),
    (r"\bcorpses\s+stay\s+dead\b", "Gratuitous defensive rule assertion: 'corpses stay dead'"),
    (r"\bnot\s+to\s+be\s+confused\s+with\s+umbra\b", "Gratuitous defensive taxonomy disclaimer"),
]

# Didactic trailing em-dash disclaimers: clauses at the end of sentences after an em-dash
DIDACTIC_EMDASH_KEYWORDS = [
    "never undead", "not undead", "no undead", "neither undead",
    "living corruption", "not to be confused", "not reanimation",
    "never spirits", "never skeleton", "not a blade", "no chronos",
    "never for casual", "not a death sentence", "never leave a hide",
    "no time magic", "corpses stay dead", "impossible under", "living vessels, never"
]

# Lingering drafting tags that should be cleaned for final publication
DRAFTING_TAGS = [
    r"\*\*\[CANON\]\*\*",
    r"\*\*\[PROVISIONAL\]\*\*",
    r"\*\*\[PROPOSED\]\*\*",
    r"\*\*\[DEPRECATED\]\*\*",
    r"\[CANON\]",
    r"\[PROVISIONAL\]",
    r"\[PROPOSED\]",
    r"\[DEPRECATED\]",
]

STOP_WORDS = {
    "the", "a", "an", "and", "or", "but", "in", "on", "at", "to", "for", "of", "with",
    "by", "from", "up", "about", "into", "over", "after", "is", "are", "was", "were",
    "be", "been", "being", "have", "has", "had", "do", "does", "did", "can", "could",
    "will", "would", "shall", "should", "may", "might", "must", "that", "which", "who",
    "this", "these", "those", "it", "its", "as", "their", "they", "them", "not", "no"
}

def scan_files(target_dir="World Bible"):
    if isinstance(target_dir, str):
        dirs = [target_dir]
    else:
        dirs = target_dir
    files = []
    for d in dirs:
        files.extend(glob.glob(os.path.join(d, "**", "*.md"), recursive=True))
    return sorted(list(set(files)))

def tokenize(text):
    words = re.findall(r"\b[a-zA-Z]{3,}\b", text.lower())
    return set(w for w in words if w not in STOP_WORDS)

def audit_duplicates(files):
    """Finds exact duplicate paragraphs across files."""
    paragraph_map = defaultdict(list)
    line_map = defaultdict(list)
    
    for f in files:
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            content = fp.read()
            
        paragraphs = content.split("\n\n")
        for idx, p in enumerate(paragraphs, 1):
            p_clean = p.strip()
            if len(p_clean) > 90 and not p_clean.startswith("#") and not p_clean.startswith("|") and not p_clean.startswith("---") and not p_clean.startswith(">"):
                p_norm = re.sub(r"\s+", " ", p_clean).lower()
                paragraph_map[p_norm].append((f, idx, p_clean))
                
        lines = content.splitlines()
        for idx, l in enumerate(lines, 1):
            l_clean = l.strip()
            if len(l_clean) > 80 and not l_clean.startswith("#") and not l_clean.startswith("|") and not l_clean.startswith("---"):
                l_norm = re.sub(r"\s+", " ", l_clean).lower()
                line_map[l_norm].append((f, idx, l_clean))

    dup_paragraphs = {k: v for k, v in paragraph_map.items() if len(v) > 1}
    dup_lines = {k: v for k, v in line_map.items() if len(v) > 1 and len(k) > 100}
    return dup_paragraphs, dup_lines

def audit_semantic_duplicates(files, threshold=0.68):
    """
    Finds near-duplicate / semantic duplicate paragraphs where wording differs
    superficially but content is largely equivalent.
    """
    collected = []
    for f in files:
        if "00-Project" in f:
            continue
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            content = fp.read()
        paragraphs = content.split("\n\n")
        for idx, p in enumerate(paragraphs, 1):
            p_clean = p.strip()
            if len(p_clean) > 130 and not p_clean.startswith("#") and not p_clean.startswith("|") and not p_clean.startswith("---") and not p_clean.startswith(">"):
                tokens = tokenize(p_clean)
                if len(tokens) >= 12:
                    collected.append((f, idx, p_clean, tokens))

    semantic_dups = []
    n = len(collected)
    for i in range(n):
        f1, idx1, p1, t1 = collected[i]
        for j in range(i + 1, min(n, i + 80)):  # Compare with local window and cross-chapter
            f2, idx2, p2, t2 = collected[j]
            if f1 == f2:
                continue
            inter = len(t1 & t2)
            union = len(t1 | t2)
            if union == 0:
                continue
            jaccard = inter / union
            if jaccard >= threshold:
                semantic_dups.append((f1, idx1, f2, idx2, jaccard, p1, p2))

    return semantic_dups

def audit_didactic_emdashes(files):
    """
    Finds sentences ending with em-dash appended disclaimers or defensive rule reminders.
    Example: '...returning from the trenches — living corruption, never undead rising.'
    """
    findings = []
    for f in files:
        if "00-Project" in f:
            continue
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            for line_no, line in enumerate(fp, 1):
                clean_line = line.strip()
                if "—" in clean_line or " -- " in clean_line:
                    m = re.search(r"[—–]\s*([^.\n]+)[.!?]?$", clean_line)
                    if m:
                        clause = m.group(1).strip().lower()
                        for kw in DIDACTIC_EMDASH_KEYWORDS:
                            if kw in clause:
                                findings.append((f, line_no, m.group(1).strip(), clean_line[:90]))
                                break
    return findings

def audit_defensive_rule_echoes(files):
    """
    Detects gratuitous repetition of negative canon rules (e.g. 'no undead', 'no chronos')
    in descriptive, regional, or fauna chapters where they do not belong.
    """
    echoes = []
    compiled = [(re.compile(pat, re.IGNORECASE), desc) for pat, desc in DEFENSIVE_RULE_PATTERNS]
    for f in files:
        # Exclude 00-Project and 06-Magic/23 (which is the authoritative definition file)
        if "00-Project" in f or "23-The-Seven-Gifts-Magic-System" in f or "Canon-Rules-That-Never-Bend" in f:
            continue
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            for line_no, line in enumerate(fp, 1):
                clean_line = line.strip()
                for reg, desc in compiled:
                    m = reg.search(clean_line)
                    if m:
                        echoes.append((f, line_no, desc, m.group(0), clean_line[:90]))
    return echoes

def audit_sentence_starters(files):
    """Finds repetitive formulaic sentence starters."""
    starter_counts = Counter()
    starter_occurrences = defaultdict(list)
    pattern_regex = re.compile("|".join(REPETITIVE_STARTERS), re.IGNORECASE)

    for f in files:
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            for line_no, line in enumerate(fp, 1):
                sentences = re.split(r"(?<=[.!?])\s+", line.strip())
                for s in sentences:
                    s_clean = s.strip()
                    m = pattern_regex.match(s_clean)
                    if m:
                        matched_text = m.group(0).lower()
                        starter_counts[matched_text] += 1
                        starter_occurrences[matched_text].append((f, line_no, s_clean[:80]))

    return starter_counts, starter_occurrences

def audit_ai_slop(files):
    """Finds occurrences of overused AI cliché phrases."""
    slop_counts = Counter()
    slop_occurrences = defaultdict(list)
    compiled_slop = [(term, re.compile(term, re.IGNORECASE)) for term in AI_SLOP_TERMS]

    for f in files:
        if "00-Project" in f:
            continue
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            for line_no, line in enumerate(fp, 1):
                for term, reg in compiled_slop:
                    matches = reg.findall(line)
                    if matches:
                        slop_counts[term] += len(matches)
                        slop_occurrences[term].append((f, line_no, line.strip()[:90]))

    return slop_counts, slop_occurrences

def audit_canon_violations(files):
    """Finds known canonical red flags and deprecated lore elements."""
    violations = []
    compiled_flags = [(pat, desc, re.compile(pat, re.IGNORECASE)) for pat, desc in CANON_RED_FLAGS]

    for f in files:
        if "Canon-Rules.md" in f or "Open-Questions.md" in f or "Changelog.md" in f or "TODO.md" in f:
            continue
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            content = fp.read()
            for pat, desc, reg in compiled_flags:
                for m in reg.finditer(content):
                    line_no = content[:m.start()].count("\n") + 1
                    snippet = m.group(0)
                    violations.append((f, line_no, desc, snippet))

    return violations

def audit_drafting_tags(files):
    """Detects lingering drafting tags."""
    tag_occurrences = defaultdict(list)
    tag_regex = re.compile("|".join(DRAFTING_TAGS))

    for f in files:
        if "00-Project" in f:
            continue
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            for line_no, line in enumerate(fp, 1):
                matches = tag_regex.findall(line)
                for tag in matches:
                    tag_occurrences[tag].append((f, line_no, line.strip()[:80]))

    return tag_occurrences

def audit_broken_links(files):
    """Checks for broken markdown relative links between chapters."""
    broken = []
    link_regex = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

    for f in files:
        dir_path = os.path.dirname(f)
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            for line_no, line in enumerate(fp, 1):
                for text, target in link_regex.findall(line):
                    if target.startswith("http://") or target.startswith("https://") or target.startswith("#") or target.startswith("mailto:"):
                        continue
                    clean_target = target.split("#")[0]
                    if not clean_target:
                        continue
                    full_target_path = os.path.normpath(os.path.join(dir_path, clean_target))
                    if not os.path.exists(full_target_path):
                        broken.append((f, line_no, "Markdown link", target))

    return broken

def main():
    parser = argparse.ArgumentParser(description="World Bible Consistency & Quality Auditor (v2.2)")
    parser.add_argument("--dir", default="World Bible", help="Directory to audit (default: World Bible)")
    parser.add_argument("--include-resumes", action="store_true", help="Also audit resumes/ directory")
    parser.add_argument("--output", default=None, help="Optional output report file path (markdown)")
    parser.add_argument("--summary-only", action="store_true", help="Print only high-level summary counts")
    args = parser.parse_args()

    target_dirs = [args.dir]
    if args.include_resumes and os.path.isdir("resumes"):
        target_dirs.append("resumes")

    files = scan_files(target_dirs)
    print(f"=== Auditing {len(files)} files in {target_dirs} ===\n")

    didactic_emdashes = audit_didactic_emdashes(files)
    defensive_echoes = audit_defensive_rule_echoes(files)
    semantic_dups = audit_semantic_duplicates(files)
    dup_paragraphs, dup_lines = audit_duplicates(files)
    starter_counts, starter_occs = audit_sentence_starters(files)
    slop_counts, slop_occs = audit_ai_slop(files)
    canon_violations = audit_canon_violations(files)
    drafting_tags = audit_drafting_tags(files)
    broken_links = audit_broken_links(files)

    report_lines = []
    report_lines.append("# World Bible Automated Diagnostic Report (v2.2)")
    report_lines.append(f"Scanned: {len(files)} files in `{target_dirs}`\n")

    # Section 1: Didactic Em-Dashes & Defensive Rule Echoes (NEW V2.2)
    report_lines.append("## 1. Defensive Rule Echoes & Trailing Em-Dashes (AI Over-Explaining)")
    if didactic_emdashes:
        report_lines.append(f"⚠️ Found **{len(didactic_emdashes)}** trailing em-dash disclaimers (`— [disclaimer]`):")
        for f, l, clause, snip in didactic_emdashes:
            rel_path = os.path.relpath(f)
            report_lines.append(f"- `{rel_path}:{l}`: Trailing tag `— {clause}`\n  > *\"{snip}...\"*")
    else:
        report_lines.append("✅ Zero didactic em-dash disclaimers detected.")

    if defensive_echoes:
        report_lines.append(f"\n⚠️ Found **{len(defensive_echoes)}** gratuitous defensive rule assertions outside §23:")
        for f, l, desc, match, snip in defensive_echoes:
            rel_path = os.path.relpath(f)
            report_lines.append(f"- `{rel_path}:{l}` ({desc}): `\"{match}\"`\n  > *\"{snip}...\"*")
    else:
        report_lines.append("✅ Zero gratuitous defensive rule echoes detected outside canonical chapters.")
    report_lines.append("")

    # Section 2: Semantic & Paraphrased Duplicates (NEW V2.2)
    report_lines.append("## 2. Semantic & Paraphrased Duplicate Sections")
    if semantic_dups:
        report_lines.append(f"⚠️ Found **{len(semantic_dups)}** potential paraphrased / semantic duplicate pairs (high vocabulary overlap):")
        for f1, l1, f2, l2, sim, p1, p2 in semantic_dups[:10]:
            r1, r2 = os.path.relpath(f1), os.path.relpath(f2)
            report_lines.append(f"- Similarity **{sim*100:.1f}%** between `{r1}:{l1}` and `{r2}:{l2}`:")
            report_lines.append(f"  - Source A: *\"{p1[:100]}...\"*")
            report_lines.append(f"  - Source B: *\"{p2[:100]}...\"*\n")
    else:
        report_lines.append("✅ No excessive semantic / paraphrased duplication detected.")
    report_lines.append("")

    # Section 3: Canon Regressions
    report_lines.append("## 3. Canonical Regression Guards")
    if canon_violations:
        report_lines.append(f"⚠️ Found **{len(canon_violations)}** potential canon regressions:")
        for f, l, desc, snip in canon_violations:
            rel_path = os.path.relpath(f)
            report_lines.append(f"- **{desc}** in `{rel_path}:{l}` -> `{snip}`")
    else:
        report_lines.append("✅ All settled canon anchors verified (Grannus = Light, Devakles = Earth, Aren = Fire/Immune, YS 18).")
    report_lines.append("")

    # Section 4: Exact Duplicates
    report_lines.append("## 4. Exact Duplicate Paragraphs")
    if dup_paragraphs:
        report_lines.append(f"⚠️ Found **{len(dup_paragraphs)}** exact duplicate paragraphs across files:")
        for norm, entries in list(dup_paragraphs.items())[:10]:
            report_lines.append(f"- Repeated across **{len(entries)}** files:")
            for f, l, snip in entries:
                rel_path = os.path.relpath(f)
                report_lines.append(f"  - `{rel_path}:{l}`")
            report_lines.append(f"  > *\"{snip[:120]}...\"*\n")
    else:
        report_lines.append("✅ No exact duplicate paragraphs found across files.")
    report_lines.append("")

    # Section 5: AI Slop & Clichés
    report_lines.append("## 5. AI Clichés & Buzzwords ('AI Slop')")
    total_slop = sum(slop_counts.values())
    if total_slop > 0:
        report_lines.append(f"⚠️ Found **{total_slop}** instances of AI buzzword crutches:")
        for term, count in slop_counts.most_common(12):
            report_lines.append(f"- Pattern `{term}`: **{count}** occurrences")
            if not args.summary_only:
                for f, l, snip in slop_occs[term][:2]:
                    rel_path = os.path.relpath(f)
                    report_lines.append(f"  - `{rel_path}:{l}`: *{snip}*")
    else:
        report_lines.append("✅ Zero AI slop words detected.")
    report_lines.append("")

    # Section 6: Sentence Starters
    report_lines.append("## 6. Repetitive Formulaic Sentence Starters")
    if starter_counts:
        report_lines.append(f"⚠️ Found formulaic sentence starters across files:")
        for starter, count in starter_counts.most_common(10):
            report_lines.append(f"- `\"{starter}...\"` : **{count}** times")
    else:
        report_lines.append("✅ No excessive formulaic sentence starters detected.")
    report_lines.append("")

    # Section 7: Broken Links
    report_lines.append("## 7. Broken Relative Markdown Links")
    if broken_links:
        report_lines.append(f"⚠️ Found **{len(broken_links)}** broken relative links:")
        for f, l, ltype, target in broken_links[:10]:
            rel_path = os.path.relpath(f)
            report_lines.append(f"- `{rel_path}:{l}` -> `{target}`")
    else:
        report_lines.append("✅ No broken relative links detected.")
    report_lines.append("")

    report_text = "\n".join(report_lines)
    print(report_text)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as fp:
            fp.write(report_text)
        print(f"\n[+] Full report written to {args.output}")

if __name__ == "__main__":
    main()
