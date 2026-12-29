"""Are the diagrams of /how-it-works/ still true?

`check.py`: each image was made from the text beside this file (every pull request).
`check.py TOOLS`: also against a checkout of FAIR-bioHeaders-Tools: each box has
evidence, every crate, engine module, operation and outcome is drawn or listed in
facts.json with a reason, and the arrows and orders are the code's.
`check.py TOOLS --online`: also the other repositories (weekly)."""
import hashlib, json, re, subprocess, sys
from pathlib import Path

HERE, ONLINE = Path(__file__).resolve().parent, "--online" in sys.argv
IMAGES = HERE.parents[1] / "images/architecture"
TOOLS = next((Path(a) for a in sys.argv[1:] if not a.startswith("--")), None)
FACTS, wrong, unreached = json.loads((HERE / "facts.json").read_text()), [], []
text = {n: (HERE / f"{n}.mmd").read_text() for n in ("family", "file-life", "inside", "result")}


made = json.loads((HERE / "made-from.json").read_text())
sha = lambda b: hashlib.sha256(b).hexdigest()
for name, source in text.items():
    image = IMAGES / f"{name}.png"
    if not image.exists() or made.get(name) != [sha(source.encode()), sha(image.read_bytes())]:
        wrong.append(f"{name}.png was not made from today's {name}.mmd: run render.sh")
if TOOLS is None:
    print("\n".join(wrong) or f"images match their text ({len(text)} diagrams)")
    sys.exit(bool(wrong))


def same(what, a, b, fix):
    if a - b: wrong.append(f"{what}: {sorted(a - b)} {fix}")


def read(path):
    """A file of the engine; if it is gone, say so and check the rest."""
    if path.exists(): return path.read_text()
    wrong.append(f"{path.relative_to(TOOLS)}, which this check reads, is gone or renamed")
    return ""


def part(where, pattern, source):
    """The code a check reads; if it is gone, say so and check the rest."""
    m = re.search(pattern, source, re.S)
    if not m: wrong.append(f"{where}: the code this check reads is gone or renamed: {pattern!r}")
    return m[m.re.groups] if m else ""


def gh(path, *args):
    for _ in range(5):
        try: r = subprocess.run(["gh", "api", *args, path], capture_output=True, text=True, timeout=15)
        except subprocess.TimeoutExpired: continue
        if r.returncode == 0: return r.stdout
        if "HTTP 404" in r.stderr: return ""
    unreached.append(path)


boxes = set(re.findall(r'^\s*(?!subgraph)(\w+)\["', text["family"], re.M))
facts = FACTS["family"]
same("family", boxes, set(facts), "drawn without evidence")
same("family", set(facts), boxes, "has evidence but is not drawn")
left_out = set(FACTS["family_not_drawn"])
crates = {p.parent.name for p in TOOLS.glob("crates/*/Cargo.toml")}
same("family", crates, {f["here"].split("/")[1] for f in facts.values() if f.get("here", "").startswith("crates/")} | left_out, "is a crate: draw it or say why not")
for box, f in facts.items():
    if "says" in f and f["says"] not in ("runs on the engine",) and not re.search(rf"\|{re.escape(f['says'])}\| {box}\b", text["family"]):
        wrong.append(f"family: the arrow to {box} should say '{f['says']}'")
    if "here" in f:
        p = TOOLS / f["here"]
        if not p.exists() or not re.search(f["has"], p.read_text()): wrong.append(f"family: {box}: {f['here']} no longer has {f['has']!r}")
    elif ONLINE:
        got = gh(f"repos/FAIR-bioHeaders/{f['repo']}/contents/{f['file']}", "-H", "Accept: application/vnd.github.raw")
        if got is not None and not re.search(f["has"], got): wrong.append(f"family: {box}: {f['repo']}/{f['file']} no longer has {f['has']!r}")
if ONLINE:
    got = gh("orgs/FAIR-bioHeaders/repos?per_page=100", "--paginate", "--jq", ".[].name")
    repos = {r for r in (got or "").split() if "-Tools-" in r or r.endswith("Nextflow")}
    if got is not None and not repos: wrong.append("family: the list of repositories came back without any")
    same("family", repos, {f["repo"] for f in facts.values() if "repo" in f} | left_out, "is a repository: draw it or say why not")

steps = set(re.findall(r'^\s*(\w+)\(\["\1<br/>', text["file-life"], re.M))
want = set(FACTS["file-life"]["steps"])
same("file-life", steps ^ want, set(), "is not both drawn and listed")
api = read(TOOLS / "crates/fair-bioheaders-tools-python/python/fair_bioheaders_tools/__init__.py")
api = part("file-life", r"\nclass Engine:.*?(?=\nclass |\Z)", api)
ops, listed = set(re.findall(r"\n    (?:async )?def ([a-z]\w*)\(", api)), want | set(FACTS["file-life_not_drawn"])
same("file-life", ops, listed, "is an engine operation: draw it or say why not")
if api: same("file-life", listed, ops, "is no longer an engine operation")

SRC = TOOLS / "crates/fair-bioheaders-tools/src"
def named(source): return set(re.findall(r'^\s*(?!subgraph)(\w+)(?:\["|\(\["|\{")', source, re.M))
def code(modules): return "".join(p.read_text() for m in modules for p in [SRC / f"{m}.rs", *SRC.glob(f"{m}/**/*.rs")] if p.exists() and "tests" not in p.name)
inside, groups = FACTS["inside"], FACTS["inside"]["modules"]
same("inside", named(text["inside"]) ^ (set(groups) | set(inside["connectors"])), set(), "is not both drawn and listed")
lib = read(SRC / "lib.rs")
mods = set(re.findall(r"^(?:pub )?mod (\w+);", lib, re.M))
listed = [m for g in groups.values() for m in g] + list(FACTS["inside_not_drawn"])
same("inside", mods, set(listed), "is an engine module: put it in a box or say why not")
if lib: same("inside", set(listed), mods, "is no longer an engine module")
if len(listed) != len(set(listed)): wrong.append("inside: a module is in two boxes")
for box, crate in inside["connectors"].items():
    if not any("fair_bioheaders_tools::binding" in p.read_text() for p in TOOLS.glob(f"crates/{crate}/src/**/*.rs")): wrong.append(f"inside: {box} no longer uses the shared interface")
def uses(a, b):
    if not any(re.search(rf"crate::(\{{[^}}]*\b)?{m}\b", code(groups[a])) for m in groups[b]): wrong.append(f"inside: no module of '{a}' uses '{b}'")
for a, bs in {"binding": ["operations", "extras"], "operations": ["reading", "rules", "checksum", "writing", "report"], "extras": ["reading", "rules", "checksum", "writing"], "rules": ["report"]}.items():
    for b in bs: uses(a, b)

result, report = FACTS["result"], read(SRC / "report.rs")
def order(what, a, b):
    if a != b: wrong.append(f"result: {what} are {b} in the engine, not {a}")
skipped = FACTS["result_not_drawn"]
layers = [x.lower() for x in re.findall(r"Layer::(\w+)", part("result", r"ALL: \[Layer; \d+\] = \[(.*?)\]", report))]
order("the layers", result["layers"], [x for x in layers if x not in skipped])
if layers: same("result", set(skipped), set(layers), "is no longer a layer of the engine")
order("the outcomes, first to last,", result["outcomes"], list(dict.fromkeys(x.lower() for x in re.findall(r"Outcome::(\w+)", part("result", r"let outcome = if.*?\n        \};", read(SRC / "engine.rs"))))))
same("result", {x.lower() for x in re.findall(r"    (\w+),", part("result", r"enum Outcome \{(.*?)\n\}", report))}, set(result["outcomes"]), "is an outcome that is not drawn")
same("result", named(text["result"]) - {"file", "first"} ^ set(result["layers"]), set(), "is not both drawn and listed")
drawn_order = re.findall(r"first -->\|\d\| (\w+)", text["result"])
order("the outcomes as drawn", drawn_order, result["outcomes"])

print("\n".join(wrong) or f"up to date ({len(text)} diagrams{', online' if ONLINE else ''})")
if unreached: print("could not reach:", *unreached, sep="\n  ")
sys.exit(1 if wrong else 2 if unreached else 0)
