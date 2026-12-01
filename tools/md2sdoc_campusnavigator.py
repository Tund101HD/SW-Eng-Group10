#!/usr/bin/env python3
"""One-off converter: SRS_CampusNavigator.md -> SRS_CampusNavigator.sdoc (StrictDoc).

Usage: md2sdoc.py <input.md> <output.sdoc>
"""
import re
import sys
from pathlib import Path

ID_RE = re.compile(r"\b(?:FR|IF|NFR|BR|C|A|TBD|UC)-?[A-Z]*-?\d+\b")
UID_RE = re.compile(r"\b((?:FR|IF|NFR)-[A-Z]+-\d{2}|BR-\d{2}|C-\d{2}|A-\d{2}|TBD-\d{2})\b")
RANGE_RE = re.compile(
    r"\b((?:FR|IF|NFR)-[A-Z]+-|BR-|C-|A-|TBD-)(\d{2}) to \1(\d{2})\b"
)

VIEWS = """\
VIEWS:
- ID: SRS
  NAME: SRS
  TAGS:
  - OBJECT_TYPE: SECTION
    VISIBLE_FIELDS:
    - NAME: TITLE
"""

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
  - TITLE: TITLE
    TYPE: String
    REQUIRED: True
  - TITLE: STATEMENT
    TYPE: String
    REQUIRED: True
  - TITLE: PRIORITY
    TYPE: SingleChoice(Must, Should, Could, Won't)
    REQUIRED: False
  - TITLE: SOURCE
    TYPE: String
    REQUIRED: True
  - TITLE: VERIFICATION
    TYPE: SingleChoice(Unit tests, Inspection, None)
    REQUIRED: True
  - TITLE: STATUS
    TYPE: SingleChoice(Elicited, Draft, Open, Agreed)
    REQUIRED: True
  - TITLE: NOTE
    TYPE: String
    REQUIRED: False
  RELATIONS:
  - TYPE: Parent
    ROLE: References
    REVERSE_ROLE: Referenced by
  - TYPE: Parent
    ROLE: Pending
    REVERSE_ROLE: Affects
  - TYPE: Parent
    ROLE: Decided by
    REVERSE_ROLE: Decides
- TAG: CONSTRAINT
  FIELDS:
  - TITLE: UID
    TYPE: String
    REQUIRED: True
  - TITLE: STATEMENT
    TYPE: String
    REQUIRED: True
  - TITLE: SOURCE
    TYPE: String
    REQUIRED: True
  - TITLE: VERIFICATION
    TYPE: SingleChoice(Unit tests, Inspection, None)
    REQUIRED: True
  - TITLE: STATUS
    TYPE: SingleChoice(Elicited, Draft, Open, Agreed)
    REQUIRED: False
  RELATIONS:
  - TYPE: Parent
    ROLE: References
    REVERSE_ROLE: Referenced by
  - TYPE: Parent
    ROLE: Pending
    REVERSE_ROLE: Affects
  - TYPE: Parent
    ROLE: Decided by
    REVERSE_ROLE: Decides
- TAG: ASSUMPTION
  FIELDS:
  - TITLE: UID
    TYPE: String
    REQUIRED: True
  - TITLE: STATEMENT
    TYPE: String
    REQUIRED: True
  - TITLE: SOURCE
    TYPE: String
    REQUIRED: True
  - TITLE: STATUS
    TYPE: SingleChoice(Elicited, Draft, Open, Agreed)
    REQUIRED: False
  RELATIONS:
  - TYPE: Parent
    ROLE: References
    REVERSE_ROLE: Referenced by
  - TYPE: Parent
    ROLE: Pending
    REVERSE_ROLE: Affects
  - TYPE: Parent
    ROLE: Decided by
    REVERSE_ROLE: Decides
- TAG: TBD
  FIELDS:
  - TITLE: UID
    TYPE: String
    REQUIRED: True
  - TITLE: TITLE
    TYPE: String
    REQUIRED: True
  - TITLE: AFFECTS_SECTIONS
    TYPE: String
    REQUIRED: False
  - TITLE: BACKGROUND
    TYPE: String
    REQUIRED: False
  - TITLE: DECISION
    TYPE: String
    REQUIRED: False
  - TITLE: STATUS
    TYPE: SingleChoice(Open, Closed)
    REQUIRED: False
- TAG: USE_CASE
  FIELDS:
  - TITLE: UID
    TYPE: String
    REQUIRED: True
  - TITLE: TITLE
    TYPE: String
    REQUIRED: True
  - TITLE: ACTOR
    TYPE: String
    REQUIRED: True
  - TITLE: PRECONDITION
    TYPE: String
    REQUIRED: False
  - TITLE: TRIGGER
    TYPE: String
    REQUIRED: False
  - TITLE: MAIN_FLOW
    TYPE: String
    REQUIRED: True
  - TITLE: ALTERNATIVE_FLOWS
    TYPE: String
    REQUIRED: False
  - TITLE: POSTCONDITION
    TYPE: String
    REQUIRED: False
  RELATIONS:
  - TYPE: Parent
    ROLE: Covers
    REVERSE_ROLE: Covered by use case
"""


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_sep(line: str) -> bool:
    return bool(re.fullmatch(r"\|?\s*:?-{3,}.*", line.strip()))


def expand_ranges(text: str) -> str:
    def rep(m):
        pre, a, b = m.group(1), int(m.group(2)), int(m.group(3))
        return ", ".join(f"{pre}{i:02d}" for i in range(a, b + 1))
    return RANGE_RE.sub(rep, text)


def ids_in(text: str) -> list[str]:
    seen = []
    for i in UID_RE.findall(expand_ranges(text)):
        if i not in seen:
            seen.append(i)
    return seen


def field(name: str, value: str, multiline: bool = False) -> str:
    value = value.strip()
    if multiline or "\n" in value:
        return f"{name}: >>>\n{value}\n<<<\n"
    return f"{name}: {value}\n"


def status_split(s: str):
    """'Open (TBD-03)' -> ('Open', ['TBD-03'], ''); 'Draft (RE proposal)' -> ('Draft', [], 'RE proposal')."""
    m = re.match(r"(\w+)\s*(?:\((.*)\))?", s)
    inner = m.group(2) or ""
    ids = ids_in(inner)
    return m.group(1), ids, ("" if ids else inner.strip())


class Doc:
    def __init__(self):
        self.out: list[str] = []
        self.nodes: dict[str, dict] = {}   # uid -> node dict (insertion ordered)
        self.order: list = []              # sequence of ("raw", str) | ("node", uid)
        self.depth = 0
        self.text_buf: list[str] = []

    # --- text handling
    def flush_text(self):
        body = "\n".join(self.text_buf).strip("\n")
        self.text_buf = []
        if body.strip():
            self.order.append(("raw", "\n[TEXT]\n" + field("STATEMENT", body, True)))

    def open_section(self, title: str, level_none: bool):
        self.flush_text()
        s = "\n[[SECTION]]\n"
        if level_none:
            s += "LEVEL: None\n"
        s += f"TITLE: {title}\n"
        self.order.append(("raw", s))
        self.depth += 1

    def close_sections(self, to_depth: int):
        self.flush_text()
        while self.depth > to_depth:
            self.order.append(("raw", "\n[[/SECTION]]\n"))
            self.depth -= 1

    def add_node(self, uid: str, node: dict):
        self.flush_text()
        assert uid not in self.nodes, f"duplicate UID {uid}"
        node.setdefault("refs", [])
        node.setdefault("pending", [])
        self.nodes[uid] = node
        self.order.append(("node", uid))


def convert(md: str) -> str:
    lines = md.splitlines()
    d = Doc()
    title = lines[0].lstrip("# ").strip()
    i = 1
    meta = {}
    # header metadata table
    while i < len(lines) and not lines[i].startswith("## "):
        ln = lines[i]
        if ln.startswith("|") and not is_sep(ln):
            c = cells(ln)
            if c[0]:
                meta[c[0]] = c[1]
        i += 1


    in_code = False
    current_h3 = ""
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            in_code = not in_code
            d.text_buf.append(ln)
            i += 1
            continue
        if in_code:
            d.text_buf.append(ln)
            i += 1
            continue
        if ln.strip() == "---":
            i += 1
            continue
        m2 = re.match(r"^## (.*)$", ln)
        m3 = re.match(r"^### (.*)$", ln)
        m4 = re.match(r"^#### (.*)$", ln)
        if m2:
            d.close_sections(0)
            t = m2.group(1).strip()
            num = re.match(r"^\d+\.\s+(.*)$", t)
            if num:
                d.open_section(num.group(1), False)
            else:
                d.open_section(t, True)
            i += 1
            continue
        if m3:
            d.close_sections(1)
            t = m3.group(1).strip()
            current_h3 = t
            num = re.match(r"^\d+\.\d+\s+(.*)$", t)
            if num:
                d.open_section(num.group(1), False)
            else:
                d.open_section(t, True)  # e.g. "B.1 Use-case diagram (refined)"
            i += 1
            continue
        if m4:
            # "#### UC2 – Book room / workstation" -> handled by following table
            uc = re.match(r"^(UC\d+[a-z]?)\s+[–-]\s+(.*)$", m4.group(1).strip())
            assert uc, ln
            i += 1
            rows = {}
            while i < len(lines) and not lines[i].startswith("|"):
                i += 1
            while i < len(lines) and lines[i].startswith("|"):
                if not is_sep(lines[i]):
                    c = cells(lines[i])
                    rows[c[0]] = c[1]
                i += 1
            rows.pop("Field", None)
            d.add_node(uc.group(1), {
                "type": "USE_CASE",
                "TITLE": uc.group(2),
                "ACTOR": rows.pop("Actor"),
                "PRECONDITION": rows.pop("Precondition", ""),
                "TRIGGER": rows.pop("Trigger", ""),
                "MAIN_FLOW": split_flow(rows.pop("Main flow"), numbered=True),
                "ALTERNATIVE_FLOWS": split_flow(rows.pop("Alternative flows", ""), numbered=False),
                "POSTCONDITION": rows.pop("Postcondition", ""),
                "covers": ids_in(rows.pop("Requirements", "")),
            })
            assert not rows, rows
            continue
        if ln.startswith("|"):
            hdr = cells(ln)
            body = []
            j = i + 1
            while j < len(lines) and lines[j].startswith("|"):
                if not is_sep(lines[j]):
                    body.append(cells(lines[j]))
                j += 1
            if hdr[0] == "ID":
                handle_id_table(d, hdr, body)
            else:
                d.text_buf.extend(lines[i:j])
            i = j
            continue
        d.text_buf.append(ln)
        i += 1
    d.close_sections(0)

    # --- relations
    known = set(d.nodes)
    for uid, n in d.nodes.items():
        if n["type"] == "TBD":
            key = "decided" if n.get("STATUS") == "Closed" else "pending"
            for target in n.pop("affects_ids"):
                if target not in known:
                    print(f"warning: {uid} affects unknown {target}", file=sys.stderr)
                    continue
                lst = d.nodes[target].setdefault(key, [])
                if uid not in lst:
                    lst.append(uid)
        elif n["type"] == "USE_CASE":
            for c in [c for c in n["covers"] if c not in known]:
                print(f"warning: {uid} covers unknown {c}", file=sys.stderr)
            n["covers"] = [c for c in n["covers"] if c in known]
    for uid, n in d.nodes.items():
        if n["type"] in ("TBD", "USE_CASE"):
            continue
        scan = " ".join(n.get(k, "") for k in ("STATEMENT", "SOURCE", "NOTE"))
        for ref in ids_in(scan):
            if ref == uid or ref not in known:
                continue
            if ref.startswith("TBD-"):
                if ref in n.get("decided", []):
                    continue
                if ref not in n["pending"]:
                    n["pending"].append(ref)
            elif ref not in n["refs"]:
                n["refs"].append(ref)
        for t in n.pop("status_tbds", []):
            if t not in n["pending"]:
                n["pending"].append(t)

    # --- emit
    out = ["[DOCUMENT]\n", f"TITLE: {title}\n"]
    if "Version" in meta:
        out.append(f"VERSION: {meta['Version']}\n")
    if "Date" in meta:
        out.append(f"DATE: {meta['Date']}\n")
    out.append("OPTIONS:\n  MARKUP: Markdown\n  VIEW_STYLE: Table\n  NODE_IN_TOC: False\n  DEFAULT_VIEW: SRS\n")
    keymap = {"Product": "Product", "Customer / system owner": "Customer",
              "Requirements Engineering team": "RE_team", "Course": "Course"}
    md_meta = [(keymap[k], v) for k, v in meta.items() if k in keymap]
    if md_meta:
        out.append("METADATA:\n" + "".join(f"  {k}: {v}\n" for k, v in md_meta))
    out.append(build_views())
    out.append("\n" + GRAMMAR)
    for kind, val in d.order:
        if kind == "raw":
            out.append(val)
        else:
            out.append(emit_node(val, d.nodes[val]))
    return "".join(out)


def split_flow(text: str, numbered: bool) -> str:
    if not text:
        return ""
    parts = re.split(r"\s(?=\d+[a-z]?\.\s)", text)
    if numbered:
        return "\n".join(parts)
    return "\n".join(f"- {p}" for p in parts)


def handle_id_table(d: Doc, hdr: list[str], body: list[list[str]]):
    h = [x.lower() for x in hdr]
    for row in body:
        r = dict(zip(h, row))
        uid = r["id"]
        if "constraint" in h:
            d.add_node(uid, {"type": "CONSTRAINT", "STATEMENT": r["constraint"],
                             "SOURCE": r["source"], "VERIFICATION": r["verification"],
                             "STATUS": r.get("status", "")})
        elif "assumption / dependency" in h:
            d.add_node(uid, {"type": "ASSUMPTION", "STATEMENT": r["assumption / dependency"],
                             "SOURCE": r["source"], "STATUS": r.get("status", "")})
        elif "question" in h:
            affects = r["affects"]
            id_part = ids_in(affects)
            rest = [p.strip() for p in affects.split(",") if not UID_RE.search(p)]
            d.add_node(uid, {"type": "TBD", "TITLE": r["question"],
                             "AFFECTS_SECTIONS": ", ".join(p for p in rest if p),
                             "BACKGROUND": r.get("background", ""),
                             "DECISION": next((v for k, v in r.items() if k.startswith("decision")), ""),
                             "STATUS": r.get("status", ""), "affects_ids": id_part})
        else:
            stmt = r.get("requirement") or r.get("rule")
            status, tbds, status_note = status_split(r["status"])
            note = "; ".join(x for x in (r.get("note") or r.get("notes", ""), status_note) if x)
            d.add_node(uid, {"type": "REQUIREMENT", "TITLE": r["title"], "STATEMENT": stmt,
                             "PRIORITY": r.get("priority", ""), "SOURCE": r["source"],
                             "VERIFICATION": r["verification"], "STATUS": status,
                             "NOTE": note, "status_tbds": tbds})


FIELD_ORDER = {
    "REQUIREMENT": ["TITLE", "STATEMENT", "PRIORITY", "SOURCE", "VERIFICATION", "STATUS", "NOTE"],
    "CONSTRAINT": ["STATEMENT", "SOURCE", "VERIFICATION", "STATUS"],
    "ASSUMPTION": ["STATEMENT", "SOURCE", "STATUS"],
    "TBD": ["TITLE", "AFFECTS_SECTIONS", "BACKGROUND", "DECISION", "STATUS"],
    "USE_CASE": ["TITLE", "ACTOR", "PRECONDITION", "TRIGGER", "MAIN_FLOW",
                 "ALTERNATIVE_FLOWS", "POSTCONDITION"],
}
# Only real multi-line content uses >>> blocks: StrictDoc renders single-line
# fields first, so short statements stay single-line to keep grammar order.
MULTILINE = {"MAIN_FLOW", "ALTERNATIVE_FLOWS"}


def build_views() -> str:
    v = VIEWS
    types = {"TEXT": ["STATEMENT"]}
    for t, fields in FIELD_ORDER.items():
        types[t] = ["UID"] + fields
    for t, fields in types.items():
        v += f"  - OBJECT_TYPE: {t}\n    VISIBLE_FIELDS:\n"
        v += "".join(f"    - NAME: {f}\n" for f in fields)
    return v


def emit_node(uid: str, n: dict) -> str:
    s = f"\n[{n['type']}]\nUID: {uid}\n"
    for k in FIELD_ORDER[n["type"]]:
        v = n.get(k, "")
        if v:
            s += field(k, v, k in MULTILINE)
    rels = []
    for r in n.get("refs", []):
        rels.append(f"- TYPE: Parent\n  VALUE: {r}\n  ROLE: References\n")
    for r in n.get("pending", []):
        rels.append(f"- TYPE: Parent\n  VALUE: {r}\n  ROLE: Pending\n")
    for r in n.get("decided", []):
        rels.append(f"- TYPE: Parent\n  VALUE: {r}\n  ROLE: Decided by\n")
    for r in n.get("covers", []):
        rels.append(f"- TYPE: Parent\n  VALUE: {r}\n  ROLE: Covers\n")
    if rels:
        s += "RELATIONS:\n" + "".join(rels)
    return s


if __name__ == "__main__":
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    dst.write_text(convert(src.read_text(encoding="utf-8")), encoding="utf-8", newline="\n")
    print(f"wrote {dst}")
