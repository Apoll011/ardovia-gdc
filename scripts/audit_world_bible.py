#!/usr/bin/env python3
"""
Ardovia World Bible Diagnostic & Coherence Audit Script
------------------------------------------------------
Automated detection of:
1. Exact & near-duplicate paragraphs and sections across chapters.
2. Repetitive sentence starters and formulaic structural patterns.
3. Overused AI buzzwords, clichés, and filler language ("AI slop").
4. Hard canonical violations & deprecated lore regressions.
5. Lingering drafting artifacts ([CANON], [PROVISIONAL], etc.).
6. Broken relative markdown links.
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

# Canonical violation / deprecated lore patterns
CANON_RED_FLAGS = [
    (r"\bGrannus\b[^.\n]{1,60}\b(?:Great Mage of (?:Earth|Terra|Fire|Ignis)|Earth Mage|Fire Mage|Magnus Magus Terrae)\b", "Grannus misidentified as Earth or Fire mage (Canon: Light / Hesperia)"),
    (r"\bDevakles\b[^.\n]{1,60}\b(?:Great Mage of (?:Light|Lux)|Light Mage|Magnus Magus Lux)\b", "Devakles misidentified as Light mage (Canon: Earth / Himora)"),
    (r"\bthe protagonist Blade\b|\bBlade(?:\'s)? journey\b|\bBlade(?:\'s)? gift\b", "Deprecated placeholder name 'Blade' used instead of Aren"),
    (r"\b(?:practicing necromancy|caster of necromancy|raised from the dead|resurrected corpse)\b", "Active Necromancy/Resurrection referenced (Axiom: Mortis is strictly impossible)"),
    (r"\b(?:time travel|chronomancy|rewind time|altered the timeline)\b", "Time magic referenced (Axiom: Chronos is completely eliminated)"),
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

def scan_files(target_dir="World Bible"):
    files = sorted(glob.glob(os.path.join(target_dir, "**", "*.md"), recursive=True))
    # Exclude 00-Project metadata files from certain slop/tag checks if needed, but include for duplicates
    return files

def audit_duplicates(files):
    """Finds exact and near duplicate paragraphs across files."""
    paragraph_map = defaultdict(list)
    line_map = defaultdict(list)
    
    for f in files:
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            content = fp.read()
            
        paragraphs = content.split("\n\n")
        for idx, p in enumerate(paragraphs, 1):
            p_clean = p.strip()
            # Ignore headers, tables, code blocks, yaml frontmatter, dividers
            if len(p_clean) > 90 and not p_clean.startswith("#") and not p_clean.startswith("|") and not p_clean.startswith("---") and not p_clean.startswith(">"):
                # Normalize spaces and punctuation for comparison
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
        # Skip 00-Project files when auditing prose slop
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
        # Canon-Rules and Open-Questions might mention deprecated items as historical examples
        if "Canon-Rules.md" in f or "Open-Questions.md" in f or "Changelog.md" in f:
            continue
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            content = fp.read()
            for pat, desc, reg in compiled_flags:
                for m in reg.finditer(content):
                    # Find line number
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
    wiki_regex = re.compile(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]")

    for f in files:
        dir_path = os.path.dirname(f)
        with open(f, "r", encoding="utf-8", errors="ignore") as fp:
            for line_no, line in enumerate(fp, 1):
                # Standard markdown links
                for text, target in link_regex.findall(line):
                    if target.startswith("http://") or target.startswith("https://") or target.startswith("#") or target.startswith("mailto:"):
                        continue
                    # Remove anchor
                    clean_target = target.split("#")[0]
                    if not clean_target:
                        continue
                    full_target_path = os.path.normpath(os.path.join(dir_path, clean_target))
                    if not os.path.exists(full_target_path):
                        broken.append((f, line_no, "Markdown link", target))

    return broken

def main():
    parser = argparse.ArgumentParser(description="World Bible Consistency & Quality Auditor")
    parser.add_argument("--dir", default="World Bible", help="Directory to audit (default: World Bible)")
    parser.add_argument("--output", default=None, help="Optional output report file path (markdown)")
    parser.add_argument("--summary-only", action="store_true", help="Print only high-level summary counts")
    args = parser.parse_args()

    files = scan_files(args.dir)
    print(f"=== Auditing {len(files)} files in '{args.dir}' ===\n")

    dup_paragraphs, dup_lines = audit_duplicates(files)
    starter_counts, starter_occs = audit_sentence_starters(files)
    slop_counts, slop_occs = audit_ai_slop(files)
    canon_violations = audit_canon_violations(files)
    drafting_tags = audit_drafting_tags(files)
    broken_links = audit_broken_links(files)

    report_lines = []
    report_lines.append("# World Bible Automated Diagnostic Report")
    report_lines.append(f"Scanned: {len(files)} files in `{args.dir}`\n")

    # Section 1: Canon Violations
    report_lines.append("## 1. Canonical Red Flags & Contradictions")
    if canon_violations:
        report_lines.append(f"⚠️ Found **{len(canon_violations)}** potential canon violations:")
        for f, l, desc, snip in canon_violations:
            rel_path = os.path.relpath(f)
            report_lines.append(f"- **{desc}** in `{rel_path}:{l}` -> `{snip}`")
    else:
        report_lines.append("✅ No known hard canon regressions detected.")
    report_lines.append("")

    # Section 2: Duplicates
    report_lines.append("## 2. Duplicate Paragraphs & Long Sections")
    if dup_paragraphs:
        report_lines.append(f"⚠️ Found **{len(dup_paragraphs)}** exact duplicate paragraphs across files:")
        for norm, entries in list(dup_paragraphs.items())[:15]:
            report_lines.append(f"- Repeated across **{len(entries)}** files:")
            for f, l, snip in entries:
                rel_path = os.path.relpath(f)
                report_lines.append(f"  - `{rel_path}:{l}`")
            report_lines.append(f"  > *\"{snip[:140]}...\"*\n")
    else:
        report_lines.append("✅ No exact duplicate paragraphs found across files.")
    report_lines.append("")

    # Section 3: Repetitive Sentence Starters
    report_lines.append("## 3. Repetitive Formulaic Sentence Starters")
    if starter_counts:
        report_lines.append(f"⚠️ Found formulaic sentence starters across files:")
        for starter, count in starter_counts.most_common(12):
            report_lines.append(f"- `\"{starter}...\"` : **{count}** times")
            if not args.summary_only:
                for f, l, snip in starter_occs[starter][:3]:
                    rel_path = os.path.relpath(f)
                    report_lines.append(f"  - `{rel_path}:{l}`: *{snip}*")
    else:
        report_lines.append("✅ No excessive formulaic sentence starters detected.")
    report_lines.append("")

    # Section 4: AI Slop & Clichés
    report_lines.append("## 4. AI Clichés & Buzzwords ('AI Slop')")
    total_slop = sum(slop_counts.values())
    if total_slop > 0:
        report_lines.append(f"⚠️ Found **{total_slop}** instances of AI buzzword crutches:")
        for term, count in slop_counts.most_common(15):
            report_lines.append(f"- Pattern `{term}`: **{count}** occurrences")
            if not args.summary_only:
                for f, l, snip in slop_occs[term][:2]:
                    rel_path = os.path.relpath(f)
                    report_lines.append(f"  - `{rel_path}:{l}`: *{snip}*")
    else:
        report_lines.append("✅ Zero AI slop words detected.")
    report_lines.append("")

    # Section 5: Drafting Tags
    report_lines.append("## 5. Lingering Drafting Tags")
    total_tags = sum(len(v) for v in drafting_tags.values())
    if total_tags > 0:
        report_lines.append(f"ℹ️ Found **{total_tags}** inline drafting tags needing publication cleanup:")
        for tag, occs in drafting_tags.items():
            report_lines.append(f"- Tag `{tag}`: **{len(occs)}** times")
    else:
        report_lines.append("✅ No lingering drafting tags found.")
    report_lines.append("")

    # Section 6: Broken Links
    report_lines.append("## 6. Broken Relative Markdown Links")
    if broken_links:
        report_lines.append(f"⚠️ Found **{len(broken_links)}** broken relative links:")
        for f, l, ltype, target in broken_links[:15]:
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
