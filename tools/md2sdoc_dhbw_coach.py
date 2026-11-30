#!/usr/bin/env python3
"""One-off converter: RE-Doc_04_Requirements_List_v0.4.md (TeamDHBP, customer-reviewed)
-> StrictDoc .sdoc.

Differences to the CampusNavigator converter:
- Requirements have no title; prio is H/M/L; NFRs carry a Class column.
- Section numbers are kept verbatim in the titles (0., F1..F11, 4.21, 4.4);
  every section is LEVEL: None and a view hides that field.
- TBD links come only from the TBD table's "Used in" column. Mentions of
  TBD-xx inside requirement text are known to be stale (see §5.1 item 1)
  and are left as plain text.
- §5.1 and §5.2 stay Markdown tables (no own IDs / v0.2 IDs).

Usage: md2sdoc_client.py <input.md> <output.sdoc>
"""
import re
import sys
from pathlib import Path

REQ_RE = re.compile(r"\bSW-[A-Z]+-\d{3}\b")
RANGE_RE = re.compile(r"\b(SW-[A-Z]+-)(\d{3}) to (?:\1)?(\d{3})\b")

GRAMMAR = """\
[GRAMMAR]
ELEMENTS:
- TAG: TEXT
  FIELDS:
  - TITLE: UID
    TYPE: String
    REQUIRED: False
  - TITLE: STATEMENT
    TYPE: String
    REQUIRED: True
- TAG: REQUIREMENT
  FIELDS:
  - TITLE: UID
    TYPE: String
    REQUIRED: True
  - TITLE: STATEMENT
    TYPE: String
    REQUIRED: True
  - TITLE: CLASS
    TYPE: String
    REQUIRED: False
  - TITLE: PRIO
    TYPE: SingleChoice(H, M, L)
    REQUIRED: True
  - TITLE: SOURCE
    TYPE: String
    REQUIRED: True
  - TITLE: ACCEPTANCE_CRITERION
    TYPE: String
    REQUIRED: True
  RELATIONS:
  - TYPE: Parent
    ROLE: References
    REVERSE_ROLE: Referenced by
  - TYPE: Parent
    ROLE: Pending
    REVERSE_ROLE: Used in
- TAG: ASSUMPTION
  FIELDS:
  - TITLE: UID
    TYPE: String
    REQUIRED: True
  - TITLE: STATEMENT
    TYPE: String
    REQUIRED: True
- TAG: TBD
  FIELDS:
  - TITLE: UID
    TYPE: String
    REQUIRED: True
  - TITLE: TITLE
    TYPE: String
    REQUIRED: True
  - TITLE: RELATED
    TYPE: String
    REQUIRED: False
  - TITLE: NOTES
    TYPE: String
    REQUIRED: False
"""


VIEWS = """\
VIEWS:
- ID: Requirements_List
  NAME: Requirements list
  TAGS:
  - OBJECT_TYPE: SECTION
    VISIBLE_FIELDS:
    - NAME: TITLE
  - OBJECT_TYPE: TEXT
    VISIBLE_FIELDS:
    - NAME: STATEMENT
  - OBJECT_TYPE: REQUIREMENT
    VISIBLE_FIELDS:
    - NAME: UID
    - NAME: STATEMENT
    - NAME: CLASS
    - NAME: PRIO
    - NAME: SOURCE
    - NAME: ACCEPTANCE_CRITERION
  - OBJECT_TYPE: ASSUMPTION
    VISIBLE_FIELDS:
    - NAME: UID
    - NAME: STATEMENT
  - OBJECT_TYPE: TBD
    VISIBLE_FIELDS:
    - NAME: UID
    - NAME: TITLE
    - NAME: RELATED
    - NAME: NOTES
"""


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_sep(line):
    return bool(re.fullmatch(r"\|?\s*:?-{3,}.*", line.strip()))


def expand(text):
    return RANGE_RE.sub(
        lambda m: ", ".join(f"{m.group(1)}{i:03d}" for i in range(int(m.group(2)), int(m.group(3)) + 1)),
        text,
    )


def req_ids(text):
    out = []
    for i in REQ_RE.findall(expand(text)):
        if i not in out:
            out.append(i)
    return out


def fld(name, value):
    value = value.strip()
    if "\n" in value:
        return f"{name}: >>>\n{value}\n<<<\n"
    return f"{name}: {value}\n"


def convert(md):
    lines = md.splitlines()
    title = lines[0].lstrip("# ").strip()
    order, nodes, buf = [], {}, []
    depth = 0

    def flush():
        body = "\n".join(buf).strip("\n")
        buf.clear()
        if body.strip():
            order.append(("raw", "\n[TEXT]\nSTATEMENT: >>>\n" + body + "\n<<<\n"))

    def open_sec(t):
        nonlocal depth
        flush()
        order.append(("raw", f"\n[[SECTION]]\nLEVEL: None\nTITLE: {t}\n"))
        depth += 1

    def close_to(d):
        nonlocal depth
        flush()
        while depth > d:
            order.append(("raw", "\n[[/SECTION]]\n"))
            depth -= 1

    def add(uid, node):
        flush()
        assert uid not in nodes, uid
        node.setdefault("refs", [])
        node.setdefault("pending", [])
        nodes[uid] = node
        order.append(("node", uid))

    i, meta = 1, []
    while not lines[i].startswith("## "):
        if lines[i].startswith("|") and not is_sep(lines[i]):
            c = cells(lines[i])
            if c[0]:
                meta.append((c[0], c[1]))
        i += 1

    while i < len(lines):
        ln = lines[i]
        if ln.strip() == "---":
            i += 1
            continue
        if ln.startswith("## "):
            close_to(0)
            open_sec(ln[3:].strip())
            i += 1
            continue
        if ln.startswith("### "):
            close_to(1)
            open_sec(ln[4:].strip())
            i += 1
            continue
        if ln.startswith("|"):
            hdr = cells(ln)
            j, body = i + 1, []
            while j < len(lines) and lines[j].startswith("|"):
                if not is_sep(lines[j]):
                    body.append(cells(lines[j]))
                j += 1
            h = [x.lower() for x in hdr]
            if h[0] == "id" and "requirement" in h:
                for row in body:
                    r = dict(zip(h, row))
                    add(r["id"], {"type": "REQUIREMENT", "STATEMENT": r["requirement"],
                                  "CLASS": r.get("class", ""), "PRIO": r["prio"],
                                  "SOURCE": r["source"],
                                  "ACCEPTANCE_CRITERION": r["acceptance criterion"]})
            elif h[0] == "id" and "assumption / dependency" in h:
                for row in body:
                    add(row[0], {"type": "ASSUMPTION", "STATEMENT": row[1]})
            elif h[0] == "id" and "open value / decision" in h:
                for row in body:
                    r = dict(zip(h, row))
                    add(r["id"], {"type": "TBD", "TITLE": r["open value / decision"],
                                  "RELATED": r["related"], "NOTES": r["notes"],
                                  "used_in": req_ids(r["used in"])})
            else:
                buf.extend(lines[i:j])
            i = j
            continue
        buf.append(ln)
        i += 1
    close_to(0)

    known = set(nodes)
    for uid, n in nodes.items():
        if n["type"] == "TBD":
            for t in n.pop("used_in"):
                assert t in known, (uid, t)
                nodes[t]["pending"].append(uid)
    for uid, n in nodes.items():
        if n["type"] != "REQUIREMENT":
            continue
        for ref in req_ids(n["STATEMENT"] + " " + n["ACCEPTANCE_CRITERION"]):
            if ref != uid and ref in known and ref not in n["refs"]:
                n["refs"].append(ref)

    out = ["[DOCUMENT]\n", f"TITLE: {title}\n"]
    version = dict(meta).get("Version", "")
    if version:
        out.append(f"VERSION: {version}\n")
    out.append("OPTIONS:\n  MARKUP: Markdown\n  VIEW_STYLE: Table\n  NODE_IN_TOC: False\n  DEFAULT_VIEW: Requirements_List\n")
    keymap = {"RE phase": "RE_phase", "Input": "Input", "Status of all requirements": "Requirement_status"}
    md_meta = [(keymap[k], v) for k, v in meta if k in keymap]
    if md_meta:
        out.append("METADATA:\n" + "".join(f"  {k}: {v}\n" for k, v in md_meta))
    out.append(VIEWS)
    out.append("\n" + GRAMMAR)
    for kind, val in order:
        if kind == "raw":
            out.append(val)
            continue
        n = nodes[val]
        s = f"\n[{n['type']}]\nUID: {val}\n"
        fields = {"REQUIREMENT": ["STATEMENT", "CLASS", "PRIO", "SOURCE", "ACCEPTANCE_CRITERION"],
                  "ASSUMPTION": ["STATEMENT"],
                  "TBD": ["TITLE", "RELATED", "NOTES"]}[n["type"]]
        for k in fields:
            if n.get(k):
                s += fld(k, n[k])
        rels = [f"- TYPE: Parent\n  VALUE: {r}\n  ROLE: References\n" for r in n["refs"]]
        rels += [f"- TYPE: Parent\n  VALUE: {r}\n  ROLE: Pending\n" for r in n["pending"]]
        if rels:
            s += "RELATIONS:\n" + "".join(rels)
        out.append(s)
    return "".join(out)


if __name__ == "__main__":
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    dst.write_text(convert(src.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
    print(f"wrote {dst}")
