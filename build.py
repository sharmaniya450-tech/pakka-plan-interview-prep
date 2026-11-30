"""Build index.html from content.md (run: python3 -I build.py)."""
import html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    return s


def blocks_to_html(lines):
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"-+", c) for c in cells):
                    rows.append(cells)
                i += 1
            head, body = rows[0], rows[1:]
            t = '<div class="table-wrap"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            for r in body:
                t += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
            out.append(t + "</tbody></table></div>")
            continue
        if ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(f"<li>{inline(lines[i][2:])}</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        out.append(f"<p>{inline(ln)}</p>")
        i += 1
    return "".join(out)


def parse(md):
    lines = md.splitlines()
    sections, intro, cur, q = [], [], None, None
    for ln in lines[1:]:
        m = re.match(r"## (.+)", ln)
        if m:
            title = m.group(1)
            if re.match(r"\d+\. ", title):
                num, name = title.split(". ", 1)
                cur = {"n": int(num), "title": name, "qs": []}
                sections.append(cur)
            continue
        qm = re.match(r"\*\*Q(\d+)\. (.+)\*\*$", ln)
        if qm and cur is not None:
            q = {"n": int(qm.group(1)), "q": qm.group(2), "lines": []}
            cur["qs"].append(q)
            continue
        if cur is None:
            intro.append(ln)
        elif q is not None:
            q["lines"].append(ln)
    for s in sections:
        for q in s["qs"]:
            q["a"] = blocks_to_html(q.pop("lines"))
            q["q"] = inline(q["q"])
    return blocks_to_html(intro), sections


def main():
    md = open(os.path.join(HERE, "content.md"), encoding="utf-8").read()
    intro, sections = parse(md)
    tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    data = json.dumps({"intro": intro, "sections": sections}, ensure_ascii=False).replace("</", "<\\/")
    out = tpl.replace("/*__DATA__*/null", data)
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(out)
    print("questions:", sum(len(s["qs"]) for s in sections), "sections:", len(sections))


main()
