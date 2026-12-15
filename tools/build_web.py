# Merges content/ into one bundle and builds the web pages.
#   web/widgets.html    preview page (content embedded), published as the Widget Bench artifact
#   web/www/index.html  the same page as a full document for the iPhone app, with local fonts
#   web/www/content.json the merged content, read by the app's native screens
# Run: python3 tools/build_web.py
import glob, json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
C = os.path.join(ROOT, "content")

topics = json.load(open(os.path.join(C, "topics.json")))
data = {"groups": topics["groups"], "topics": topics["topics"], "widgets": topics["widgets"], "cards": [], "problems": [], "terms": [], "quiz": []}
for unit in sorted(glob.glob(os.path.join(C, "*", ""))):
    for name, key in (("flashcards", "cards"), ("practice", "problems"), ("glossary", "terms"), ("quiz", "questions")):
        f = os.path.join(unit, name + ".json")
        if os.path.exists(f):
            data["quiz" if key == "questions" else key] += json.load(open(f))[key]

known = {t["id"] for t in data["topics"]}
for key in ("cards", "problems", "terms", "quiz"):
    for x in data[key]:
        assert x["topics"] and set(x["topics"]) <= known, (key, x.get("id"), x["topics"])

# Plain-text titles for native lists, which do not run MathJax.
SUB = dict(zip("0123456789aeoxhklmnpstijruv+-", "₀₁₂₃₄₅₆₇₈₉ₐₑₒₓₕₖₗₘₙₚₛₜᵢⱼᵣᵤᵥ₊₋"))
def plain(t):
    def math(m):
        s = re.sub(r"\\mathrm\{([^}]*)\}", r"\1", m.group(1))
        s = re.sub(r"_\{([^}]*)\}|_(\w)", lambda g: "".join(SUB.get(ch, ch) for ch in (g.group(1) or g.group(2))), s)
        return re.sub(r"\\(\w+)", lambda g: {"lambda": "λ", "Gamma": "Γ", "Omega": "Ω", "pi": "π"}.get(g.group(1), g.group(1)), s).replace("{", "").replace("}", "")
    return re.sub(r"\$([^$]*)\$", math, t)
for p in data["problems"]:
    p["titleText"] = plain(p["title"])
for t in data["topics"]:
    t["counts"] = {k: sum(t["id"] in x["topics"] for x in data[k]) for k in ("cards", "problems", "terms", "quiz")}

# Glossary diagrams, drawn once each and shared by every term that uses them
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import glossary_figs
used = sorted({t["figure"] for t in data["terms"] if t.get("figure")})
data["figures"] = {k: glossary_figs.build(k) for k in used}
# Setup diagrams for practice problems (tools/problem_figs.py)
import problem_figs
for p in data["problems"]:
    svg = problem_figs.build(p["id"])
    if svg:
        p["figure"] = "prob-" + p["id"]; data["figures"][p["figure"]] = svg
assert set(problem_figs.IDS) <= {p["id"] for p in data["problems"]}, set(problem_figs.IDS) - {p["id"] for p in data["problems"]}

# Reference tables (tools/tables_data.py): data for the page, a widget per table, and its tab and section
import tables_data, html as _html
data["tables"] = {k: {"title": v["title"], "sets": {s: [t, [[g, [list(r) for r in rows]] for g, rows in gs]] for s, (t, gs) in v["sets"].items()}}
                  for k, v in tables_data.TABLES.items()}
for k, v in tables_data.TABLES.items():
    data["widgets"][k] = {"title": v["title"], "topic": v["topics"][0], "table": True}
    for t in data["topics"]:
        if t["id"] in v["topics"] and k not in t["widgets"]:
            t["widgets"].append(k)
def table_section(k, v):
    opts = "".join(f'<option value="{s}">{_html.escape(t)}</option>' for s, (t, _) in v["sets"].items())
    if len(v["sets"]) > 1: opts += '<option value="all">Everything</option>'
    return (f'<section class="w" id="{k}" data-table hidden>\n  <h2>{v["title"]}</h2>\n  <p class="lead">{v["lead"]} Pick a set, or search by name.</p>\n'
            f'  <div class="controls">\n    <label class="wide"><span class="lt">Show</span><select id="{k}-set">{opts}</select></label>\n'
            f'    <label class="wide"><span class="lt">Search</span><input type="search" id="{k}-q" placeholder="Search this table" aria-label="Search the table"></label>\n'
            f'  </div>\n  <div id="{k}-list" class="ctab"></div>\n</section>\n')
# Groups: each topic in exactly one group, topics listed in group order. A group's widgets are its
# topics' widgets in order, without repeats; its counts cover items tagged with any of its topics.
grouped = [t for g in data["groups"] for t in g["topics"]]
assert sorted(grouped) == sorted(known) and len(grouped) == len(set(grouped)), "every topic must be in exactly one group"
assert [t["id"] for t in data["topics"]] == grouped, "list topics in group order"
for g in data["groups"]:
    members = set(g["topics"]); seen = set()
    g["widgets"] = [w for t in data["topics"] if t["id"] in members for w in t["widgets"] if not (w in seen or seen.add(w))]
    g["widgets"] = [w for w in g["widgets"] if w not in data["tables"]] + [w for w in g["widgets"] if w in data["tables"]]   # tables last
    g["counts"] = {k: sum(bool(members & set(x["topics"])) for x in data[k]) for k in ("cards", "problems", "terms", "quiz")}
TABLE_TABS = "".join(f'    <button role="tab" data-t="{k}">{v["title"]}</button>\n' for k, v in tables_data.TABLES.items())
TABLE_SECTIONS = "".join(table_section(k, v) for k, v in tables_data.TABLES.items())

blob = json.dumps(data, ensure_ascii=False)
page = os.path.join(ROOT, "web", "widgets.html")
s = open(page).read()
tag = '<script id="content" type="application/json">'
s = re.sub(r"(<!-- tables:tabs[^>]*-->\n).*?([ \t]*<!-- /tables:tabs -->)", lambda m: m.group(1) + TABLE_TABS + m.group(2), s, count=1, flags=re.S)
s = re.sub(r"(<!-- tables:sections[^>]*-->\n).*?(<!-- /tables:sections -->)", lambda m: m.group(1) + TABLE_SECTIONS + m.group(2), s, count=1, flags=re.S)
s = re.sub(re.escape(tag) + r".*?</script>", lambda m: tag + blob.replace("</", "<\\/") + "</script>", s, count=1, flags=re.S)
open(page, "w").write(s)

www = os.path.join(ROOT, "web", "www")
os.makedirs(www, exist_ok=True)
app = re.sub(r'<link rel="preconnect"[^>]*>\s*<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>',
             '<link rel="stylesheet" href="vendor/fonts.css">', s, count=1)
assert "fonts.googleapis" not in app
head = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        '<!-- Generated by tools/build_web.py from web/widgets.html. Do not edit. -->\n')
app = re.sub(r'<meta name="claude:[^>]*>\n?', "", app)
i = app.index("</style>") + len("</style>")
open(os.path.join(www, "index.html"), "w").write(head + app[:i] + "\n</head>\n<body>\n" + app[i:] + "\n</body>\n</html>\n")
json.dump(data, open(os.path.join(www, "content.json"), "w"), ensure_ascii=False, indent=1)
print("built", {k: len(data[k]) for k in ("cards", "problems", "terms", "quiz")})
