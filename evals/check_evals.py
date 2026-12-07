"""Check that every skill and reference named in evals/evals.json exists, and every skill's own references are named in its SKILL.md."""
import json, os, re, glob, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
skills = os.path.join(root, "skills")
errors = []
data = json.load(open(os.path.join(root, "evals", "evals.json")))
for e in data["evals"]:
    for s in e["expected_skills"]:
        if not os.path.exists(os.path.join(skills, s, "SKILL.md")):
            errors.append(f"eval {e['id']}: skill {s} missing")
    for r in e["expected_references"]:
        if not os.path.exists(os.path.join(skills, r)):
            errors.append(f"eval {e['id']}: {r} missing")
CROSS = re.compile(r"\.\./(lyra-[\w\-]+)/references/([\w\-/]+\.md)")
OWN = re.compile(r"(?<![\w\-]/)references/([\w\-/]+\.md)")
OLD = re.compile(r"`lyra-[\w\-]+` *→ *`references/")
cross_count = 0
for sk in sorted(os.listdir(skills)):
    p = os.path.join(skills, sk, "SKILL.md")
    if not os.path.exists(p):
        continue
    text = open(p).read()
    named = set(OWN.findall(text))
    refdir = os.path.join(skills, sk, "references")
    present = {os.path.relpath(f, refdir) for f in glob.glob(os.path.join(refdir, "**", "*.md"), recursive=True)}
    for f in present - named:
        errors.append(f"{sk}: references/{f} is never named in SKILL.md")
    for f in sorted(named - present):
        errors.append(f"{sk}: SKILL.md names references/{f}, which does not exist")
    for md in [p] + sorted(glob.glob(os.path.join(refdir, "**", "*.md"), recursive=True)):
        rel = os.path.relpath(md, skills)
        for n, line in enumerate(open(md), 1):
            for m in CROSS.finditer(line):
                cross_count += 1
                if not os.path.exists(os.path.join(skills, m.group(1), "references", m.group(2))):
                    errors.append(f"{rel}:{n}: ../{m.group(1)}/references/{m.group(2)} missing")
            for m in OWN.finditer(line):
                if "*" in m.group(0):
                    continue
                if not os.path.exists(os.path.join(refdir, m.group(1))):
                    errors.append(f"{rel}:{n}: references/{m.group(1)} missing in {sk}")
            if OLD.search(line):
                errors.append(f"{rel}:{n}: old pointer format, use ../<skill>/references/<file>.md")
print("\n".join(errors) if errors else f"OK: {len(data['evals'])} evals, all skills and references found, {cross_count} links to other skills resolve")
sys.exit(1 if errors else 0)
