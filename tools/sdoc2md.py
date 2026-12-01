#!/usr/bin/env python3
"""Export a StrictDoc .sdoc back to the team's Markdown table layout.

StrictDoc's own `--formats markdown` writes one heading per requirement.
This script writes the layout the documents were exchanged in: one table
per group of requirements, the TBD list with its "Affects"/"Used in" column
rebuilt from the Pending relations, and use cases as Field/Content tables.

Two layouts are detected from the document grammar:
  srs      SRS_CampusNavigator.sdoc       (REQUIREMENT has PRIORITY, USE_CASE exists)
  reqlist  RE-Doc_04_Requirements_List    (REQUIREMENT has PRIO)

Usage:
  python tools/sdoc2md.py <file.sdoc> [-o <out.md>]
Default output: output/markdown/<file>.md
"""
from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path

from strictdoc.formats.sdoc.reader import SDReader

# --------------------------------------------------------------------------- model helpers


def text(field) -> str:
    if field is None:
        return ""
    out = []
    for part in field.parts:
        if isinstance(part, str):
            out.append(part)
        else:  # InlineLink / Anchor written by the web editor
            out.append(getattr(part, "value", str(part)))
    return "".join(out).strip("\n")


def val(node, name: str) -> str:
    return text(node.get_field_by_name(name)) if name in node.ordered_fields_lookup else ""


def walk(nodes):
    for n in nodes:
        yield n
        if getattr(n, "section_contents", None):
            yield from walk(n.section_contents)


def cell(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ").strip()


def table(header: list[str], rows: list[list[str]]) -> str:
    head = "|" + "|".join(f" {h} " if h else " " for h in header) + "|"
    lines = [head, "|" + "---|" * len(header)]
    lines += ["| " + " | ".join(cell(c) for c in r) + " |" for r in rows]
    return "\n".join(lines)


def compress(uids: list[str]) -> str:
    """FR-BOOK-01, -02, -03 -> 'FR-BOOK-01 to FR-BOOK-03'; runs of < 3 stay listed."""
    out, i = [], 0
    split = [re.match(r"^(.*?)(\d+)$", u) for u in uids]
    while i < len(uids):
        j = i
        while (
            j + 1 < len(uids) and split[j] and split[j + 1]
            and split[j + 1].group(1) == split[i].group(1)
            and int(split[j + 1].group(2)) == int(split[j].group(2)) + 1
        ):
            j += 1
        if j - i >= 2:
            out.append(f"{uids[i]} to {uids[j]}")
        else:
            out.extend(uids[i:j + 1])
        i = j + 1
    return ", ".join(out)


class Doc:
    def __init__(self, path: Path):
        self.doc = SDReader.read(path.read_text(encoding="utf-8"), str(path))
        self.used_in: dict[str, list[str]] = defaultdict(list)  # TBD -> requirements, doc order
        for n in walk(self.doc.section_contents):
            for r in getattr(n, "relations", []) or []:
                if r.role in ("Pending", "Decided by"):
                    self.used_in[r.ref_uid].append(n.reserved_uid)
        grammar = self.doc.grammar
        req = grammar.elements_by_type.get("REQUIREMENT")
        fields = {f.title for f in req.fields} if req else set()
        self.layout = "reqlist" if "PRIO" in fields else "srs"

    def meta(self) -> dict[str, str]:
        cm = self.doc.config.custom_metadata
        if not cm:
            return {}
        return {e.key: "".join(p if isinstance(p, str) else getattr(p, "value", "") for p in e.parts)
                for e in cm.entries}


def rels(node, role: str) -> list[str]:
    return [r.ref_uid for r in (node.relations or []) if r.role == role]


# --------------------------------------------------------------------------- layouts


class SrsLayout:
    META = [("Product", "Product"), ("Customer", "Customer / system owner"),
            ("RE_team", "Requirements Engineering team"), ("Course", "Course")]

    def __init__(self, d: Doc):
        self.d = d

    def header(self) -> list[str]:
        m, cfg = self.d.meta(), self.d.doc.config
        rows = [[label, m[key]] for key, label in self.META if key in m]
        if cfg.version:
            rows.append(["Version", cfg.version])
        if cfg.date:
            rows.append(["Date", cfg.date])
        return [f"# {self.d.doc.title}", "", table(["", ""], rows)]

    def heading(self, sec, depth: int, number: str | None) -> str:
        title = val(sec, "TITLE")
        if number is None:
            return f"{'#' * (depth + 1)} {title}"
        return f"{'#' * (depth + 1)} {number}{'.' if depth == 1 else ''} {title}"

    def numbered(self) -> bool:
        return True

    def group(self, node_type: str, nodes: list) -> str:
        if node_type == "REQUIREMENT":
            with_note = any(val(n, "NOTE") for n in nodes)
            with_prio = any(val(n, "PRIORITY") for n in nodes)  # dropped in v0.3
            hdr = ["ID", "Title", "Requirement", "Priority", "Source", "Verification", "Status"]
            hdr[2] = "Rule" if all(n.reserved_uid.startswith("BR-") for n in nodes) else "Requirement"
            if not with_prio:
                hdr.remove("Priority")
            if with_note:
                hdr.append("Note")
            rows = []
            for n in nodes:
                status = val(n, "STATUS")
                if status == "Open" and rels(n, "Pending"):
                    status = f"Open ({', '.join(rels(n, 'Pending'))})"
                row = [n.reserved_uid, val(n, "TITLE"), val(n, "STATEMENT")]
                row += [val(n, "PRIORITY")] if with_prio else []
                row += [val(n, "SOURCE"), val(n, "VERIFICATION"), status]
                if with_note:
                    row.append(val(n, "NOTE"))
                rows.append(row)
            return table(hdr, rows)
        if node_type == "CONSTRAINT":
            st = any(val(n, "STATUS") for n in nodes)
            return table(["ID", "Constraint", "Source", "Verification"] + (["Status"] if st else []),
                         [[n.reserved_uid, val(n, "STATEMENT"), val(n, "SOURCE"), val(n, "VERIFICATION")]
                          + ([val(n, "STATUS")] if st else []) for n in nodes])
        if node_type == "ASSUMPTION":
            st = any(val(n, "STATUS") for n in nodes)
            return table(["ID", "Assumption / dependency", "Source"] + (["Status"] if st else []),
                         [[n.reserved_uid, val(n, "STATEMENT"), val(n, "SOURCE")]
                          + ([val(n, "STATUS")] if st else []) for n in nodes])
        if node_type == "TBD":
            # v0.2: Background column (open TBDs); v0.3: Decision + Status (closed TBDs)
            cols = [(f, h) for f, h in (("BACKGROUND", "Background"), ("DECISION", "Decision (meeting 3, put into concrete words)"),
                                        ("STATUS", "Status")) if any(val(n, f) for n in nodes)]
            rows = []
            for n in nodes:
                affects = self.d.used_in.get(n.reserved_uid, []) + (
                    [val(n, "AFFECTS_SECTIONS")] if val(n, "AFFECTS_SECTIONS") else [])
                rows.append([n.reserved_uid, val(n, "TITLE"), ", ".join(affects)] + [val(n, f) for f, _ in cols])
            return table(["ID", "Question", "Affects"] + [h for _, h in cols], rows)
        if node_type == "USE_CASE":
            out = []
            for n in nodes:
                alt = " ".join(re.sub(r"^- ", "", l) for l in val(n, "ALTERNATIVE_FLOWS").splitlines())
                rows = [["Actor", val(n, "ACTOR")], ["Precondition", val(n, "PRECONDITION")],
                        ["Trigger", val(n, "TRIGGER")], ["Main flow", " ".join(val(n, "MAIN_FLOW").splitlines())],
                        ["Alternative flows", alt], ["Postcondition", val(n, "POSTCONDITION")],
                        ["Requirements", compress(rels(n, "Covers"))]]
                out.append(f"#### {n.reserved_uid} – {val(n, 'TITLE')}\n\n" + table(["Field", "Content"], [r for r in rows if r[1]]))
            return "\n\n".join(out)
        raise ValueError(f"unexpected node type {node_type}")


class ReqListLayout(SrsLayout):
    META = [("RE_phase", "RE phase"), ("Input", "Input"), ("Requirement_status", "Status of all requirements")]

    def header(self) -> list[str]:
        m, cfg = self.d.meta(), self.d.doc.config
        rows = [["Version", cfg.version]] if cfg.version else []
        rows += [[label, m[key]] for key, label in self.META if key in m]
        return [f"# {self.d.doc.title}", "", table(["", ""], rows)]

    def numbered(self) -> bool:
        return False  # numbers are part of the section titles

    def group(self, node_type: str, nodes: list) -> str:
        if node_type == "REQUIREMENT":
            with_class = any(val(n, "CLASS") for n in nodes)
            hdr = ["ID", "Requirement"] + (["Class"] if with_class else []) + ["Prio", "Source", "Acceptance criterion"]
            rows = [[n.reserved_uid, val(n, "STATEMENT")] + ([val(n, "CLASS")] if with_class else [])
                    + [val(n, "PRIO"), val(n, "SOURCE"), val(n, "ACCEPTANCE_CRITERION")] for n in nodes]
            return table(hdr, rows)
        if node_type == "ASSUMPTION":
            return table(["ID", "Assumption / dependency"], [[n.reserved_uid, val(n, "STATEMENT")] for n in nodes])
        if node_type == "TBD":
            rows = [[n.reserved_uid, val(n, "TITLE"), ", ".join(self.d.used_in.get(n.reserved_uid, [])) or "–",
                     val(n, "RELATED"), val(n, "NOTES")] for n in nodes]
            return table(["ID", "Open value / decision", "Used in", "Related", "Notes"], rows)
        raise ValueError(f"unexpected node type {node_type}")


# --------------------------------------------------------------------------- export


def export(path: Path) -> str:
    d = Doc(path)
    lay = ReqListLayout(d) if d.layout == "reqlist" else SrsLayout(d)
    blocks: list[str] = ["\n".join(lay.header())]

    def emit(nodes, depth: int, prefix: list[int]):
        counter = 0
        group_type, group = None, []

        def flush():
            nonlocal group_type, group
            if group:
                blocks.append(lay.group(group_type, group))
            group_type, group = None, []

        for n in nodes:
            if n.node_type == "SECTION":
                flush()
                level = val(n, "LEVEL")
                number = None
                if lay.numbered() and level != "None":
                    counter += 1
                    number = ".".join(map(str, prefix + [counter]))
                if depth == 1 and seen_top[0]:
                    blocks.append("---")
                if depth == 1:
                    seen_top[0] = True
                blocks.append(lay.heading(n, depth, number))
                emit(n.section_contents, depth + 1, prefix + [counter])
            elif n.node_type == "TEXT":
                flush()
                blocks.append(val(n, "STATEMENT"))
            else:
                if n.node_type != group_type:
                    flush()
                    group_type = n.node_type
                group.append(n)
        flush()

    seen_top = [False]
    emit(d.doc.section_contents, 1, [])
    return "\n\n".join(b for b in blocks if b.strip()) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("sdoc", type=Path)
    ap.add_argument("-o", "--output", type=Path)
    args = ap.parse_args()
    out = args.output or Path("output/markdown") / (args.sdoc.stem + ".md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(export(args.sdoc), encoding="utf-8", newline="\n")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
