#!/usr/bin/env python3
"""Check C# XML documentation comments against the rules of documenting-dotnet-code.

Usage:
    python3 check_doc_comments.py [--phrasings FILE] PATH [PATH ...]

PATH is a .cs file or a folder, searched recursively (bin/ and obj/ are skipped). Pass the
whole project or repository folder even to check one file: the folder is also where the script
looks for the methods a member calls (case C candidates) and for enum types.

--phrasings is the repository's .doc-comments.yaml. Without it, the script looks for
.doc-comments.yaml in the first PATH and its parent folders, up to the folder holding .git;
if there is none, it uses the English phrasings.

The check is syntactic (no compiler): what it cannot resolve without guessing is listed apart,
never guessed. Standard library only.

Output: three sections, each one line per item, sorted by file then line.
    Findings     File:line  Category  Member  text     (categories: Missing, Contradiction, Convention)
    Unresolved   File:line  Member  text               (check by reading the code)
    Candidates   File:line  Member  text               (case C: document only with a source)

Exit code: 0 when there is no finding, 1 when there is at least one, 2 on a usage error.
"""

import os
import re
import sys

# English phrasings, from Microsoft's conventions. "…" marks free text; {type} is the type
# name; a list holds several accepted forms. A repository's .doc-comments.yaml replaces any of
# these keys.
DEFAULT_PHRASINGS = {
    "property_get": "Gets …",
    "property_get_set": "Gets or sets …",
    "property_get_init": "Gets or initializes …",
    "bool_property_get": "Gets a value that indicates whether …",
    "bool_property_get_set": "Gets or sets a value that indicates whether …",
    "bool_property_get_init": "Gets or initializes a value that indicates whether …",
    "constructor_class": 'Initializes a new instance of the <see cref="{type}"/> class.',
    "constructor_struct": 'Initializes a new instance of the <see cref="{type}"/> struct.',
    "bool_param": '<see langword="true"/> to …; otherwise, <see langword="false"/>.',
    "bool_return": [
        '<see langword="true"/> if …; otherwise, <see langword="false"/>.',
        '<see langword="true"/> if …; otherwise, <see langword="false"/>, and ….',
    ],
    "out_param": "When this method returns, contains …. This parameter is treated as uninitialized.",
    "enum_param": "One of the enumeration values that specifies …",
    "default_value": "The default is ….",
    "or_separator": "-or-",
    "exception_forbidden_starts": ["Thrown", "Throws", "Raised", "Occurs when", "If "],
}

# Guard helpers of the .NET base library and the exceptions each one throws.
GUARDS = {
    ("ArgumentNullException", "ThrowIfNull"): ["ArgumentNullException"],
    ("ArgumentException", "ThrowIfNullOrEmpty"): ["ArgumentNullException", "ArgumentException"],
    ("ArgumentException", "ThrowIfNullOrWhiteSpace"): ["ArgumentNullException", "ArgumentException"],
    ("ObjectDisposedException", "ThrowIf"): ["ObjectDisposedException"],
}
RANGE_GUARDS = {
    "ThrowIfZero", "ThrowIfNegative", "ThrowIfNegativeOrZero", "ThrowIfEqual", "ThrowIfNotEqual",
    "ThrowIfGreaterThan", "ThrowIfGreaterThanOrEqual", "ThrowIfLessThan", "ThrowIfLessThanOrEqual",
}

MODIFIERS = {
    "public", "private", "protected", "internal", "static", "virtual", "override", "abstract",
    "sealed", "readonly", "extern", "unsafe", "new", "async", "partial", "required", "file",
    "volatile", "const", "implicit", "explicit",
}
KEYWORDS = MODIFIERS | {
    "if", "while", "for", "foreach", "switch", "using", "lock", "return", "throw", "catch",
    "typeof", "nameof", "sizeof", "default", "when", "checked", "unchecked", "fixed", "base",
    "this", "await", "is", "as", "out", "ref", "in", "params", "var", "void", "operator",
}
TYPE_RE = re.compile(r"\b(record\s+struct|record\s+class|record|class|struct|interface|enum)\s+([A-Za-z_]\w*)")


# ---------------------------------------------------------------- reading the source


def blank_code(text):
    """Return text with comments, string and char contents and preprocessor lines replaced
    by spaces, newlines kept, so that offsets and line numbers stay valid."""
    out = list(text)
    n = len(text)

    def wipe(a, b):
        for k in range(a, min(b, n)):
            if out[k] != "\n":
                out[k] = " "

    i = 0
    at_line_start = True
    while i < n:
        c = text[i]
        if at_line_start and c == "#":
            j = text.find("\n", i)
            j = n if j < 0 else j
            wipe(i, j)
            i = j
            continue
        if c == "\n":
            at_line_start = True
            i += 1
            continue
        if not c.isspace():
            at_line_start = False
        if text.startswith("//", i):
            j = text.find("\n", i)
            j = n if j < 0 else j
            wipe(i, j)
            i = j
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = n if j < 0 else j + 2
            wipe(i, j)
            i = j
        elif text.startswith('"""', i):
            q = 3
            while i + q < n and text[i + q] == '"':
                q += 1
            j = text.find('"' * q, i + q)
            j = n if j < 0 else j + q
            wipe(i + 1, j - 1)
            i = j
        elif c == '"':
            verbatim = i > 0 and text[i - 1] == "@" or (i > 1 and text[i - 2:i] in ("@$", "$@"))
            j = i + 1
            while j < n:
                if verbatim and text[j] == '"' and j + 1 < n and text[j + 1] == '"':
                    j += 2
                    continue
                if not verbatim and text[j] == "\\":
                    j += 2
                    continue
                if text[j] == '"' or (not verbatim and text[j] == "\n"):
                    break
                j += 1
            wipe(i + 1, j)
            i = j + 1
        elif c == "'":
            j = i + 1
            if j < n and text[j] == "\\":
                j += 2
            j = text.find("'", j)
            j = n if j < 0 else j
            wipe(i + 1, j)
            i = j + 1
        else:
            i += 1
    return "".join(out)


def match_close(code, start):
    """Offset just after the bracket that closes the one at start."""
    pairs = {"{": "}", "(": ")", "[": "]"}
    stack = []
    for k in range(start, len(code)):
        ch = code[k]
        if ch in pairs:
            stack.append(pairs[ch])
        elif stack and ch == stack[-1]:
            stack.pop()
            if not stack:
                return k + 1
    return len(code)


def find_at_depth0(code, start, tokens):
    """First offset from start where code has one of tokens outside brackets.
    Tokens are "{", ";" and "=>"; an "=>" inside "operator =>" cannot occur in C#."""
    depth = 0
    for k in range(start, len(code)):
        ch = code[k]
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth -= 1
        elif depth == 0:
            if "=>" in tokens and code.startswith("=>", k):
                return k
            if ch in tokens and ch in "{;":
                return k
    return len(code)


class Source:
    def __init__(self, path, display):
        with open(path, encoding="utf-8-sig") as handle:
            self.text = handle.read()
        self.display = display
        self.code = blank_code(self.text)
        self.lines = self.text.split("\n")
        self.starts = [0]
        for line in self.lines:
            self.starts.append(self.starts[-1] + len(line) + 1)

    def line_of(self, offset):
        lo, hi = 0, len(self.starts) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if self.starts[mid] <= offset:
                lo = mid
            else:
                hi = mid - 1
        return lo + 1

    def doc_above(self, line):
        """The /// block that ends just above line (1-based), skipping attribute lines."""
        k = line - 2
        while k >= 0 and self.lines[k].strip().startswith("[") and not self.lines[k].strip().startswith("///"):
            k -= 1
        end = k
        while k >= 0 and self.lines[k].strip().startswith("///"):
            k -= 1
        if end == k:
            return None
        return Doc(self.lines[k + 1:end + 1], k + 2)


class Doc:
    def __init__(self, lines, first_line):
        self.first_line = first_line
        self.raw_lines = [re.sub(r"^\s*/// ?", "", l) for l in lines]
        self.text = "\n".join(self.raw_lines)
        self.inherit = re.search(r"<inheritdoc\b", self.text) is not None
        self.summary = self._tag("summary")
        self.returns = self._tag("returns")
        self.params = {m.group(1): norm(m.group(2)) for m in
                       re.finditer(r'<param\s+name\s*=\s*"([^"]+)"\s*>(.*?)</param>', self.text, re.S)}
        self.exceptions = []
        for m in re.finditer(r'<exception\s+cref\s*=\s*"([^"]+)"\s*>(.*?)</exception>', self.text, re.S):
            self.exceptions.append((simple_name(m.group(1)), norm(m.group(2)), self.line_of(m.start())))

    def _tag(self, name):
        m = re.search(r"<%s\b[^>]*>(.*?)</%s>" % (name, name), self.text, re.S)
        return norm(m.group(1)) if m else None

    def line_of(self, offset):
        return self.first_line + self.text.count("\n", 0, offset)

    def tag_line(self, pattern):
        m = re.search(pattern, self.text)
        return self.line_of(m.start()) if m else self.first_line


def norm(s):
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"\s*/>", "/>", s)


def simple_name(cref):
    name = re.sub(r"^[A-Z]:", "", cref.strip())
    name = re.sub(r"[{<].*$", "", name)
    return name.split(".")[-1]


# ---------------------------------------------------------------- members


class Member:
    def __init__(self, src, kind, name, type_name, type_kind, header, start, body):
        self.src, self.kind, self.name = src, kind, name
        self.type_name, self.type_kind = type_name, type_kind
        self.header, self.start, self.body = header, start, body
        self.line = src.line_of(start)
        self.doc = src.doc_above(self.line)
        self.return_type = None
        self.params = []
        self.throws = {}      # exception type -> first line
        self.unresolved = []  # (line, text)

    @property
    def label(self):
        if self.kind == "type":
            return self.name
        return "%s.%s" % (self.type_name, ".ctor" if self.kind == "ctor" else self.name)


def split_params(text):
    parts, depth, cur = [], 0, ""
    for ch in text:
        if ch in "<([{":
            depth += 1
        elif ch in ">)]}":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append(cur)
            cur = ""
        else:
            cur += ch
    if cur.strip():
        parts.append(cur)
    result = []
    for p in parts:
        p = re.sub(r"\[[^\]]*\]", " ", p)
        p = p.split("=")[0].strip()
        tokens = p.split()
        if len(tokens) < 2:
            continue
        mods = [t for t in tokens[:-2] if t in ("this", "ref", "out", "in", "params", "scoped", "readonly")]
        result.append({"name": tokens[-1], "type": tokens[-2], "mods": mods})
    return result


def parse_type_body(src, type_name, type_kind, body_start, body_end, members):
    """Split one type body into members (nested types are parsed on their own)."""
    code = src.code
    p = body_start
    while p < body_end:
        while p < body_end and (code[p].isspace() or code[p] == ";"):
            p += 1
        if p >= body_end:
            break
        stop = find_at_depth0(code, p, ("{", ";", "=>"))
        stop = min(stop, body_end)
        header = code[p:stop]
        bare = re.sub(r"^\s*(\[[^\]]*\]\s*)+", "", header).strip()
        if stop >= body_end:
            break
        if code.startswith("=>", stop):
            end = find_at_depth0(code, stop, (";",)) + 1
            body = code[stop:end]
        elif code[stop] == "{":
            end = match_close(code, stop)
            body = code[stop:end]
            rest = code[end:body_end].lstrip()
            if rest.startswith("=") and not rest.startswith("=>"):
                end = find_at_depth0(code, end, (";",)) + 1
        else:
            end = stop + 1
            body = None
        if TYPE_RE.search(bare) and not re.search(r"\bwhere\b", bare.split("(")[0]):
            p = end
            continue
        member = classify(src, type_name, type_kind, bare, p + (len(header) - len(header.lstrip())), body)
        if member:
            members.append(member)
        p = end


def classify(src, type_name, type_kind, bare, start, body):
    words = re.findall(r"[A-Za-z_]\w*", bare.split("(")[0])
    if any(w in ("event", "delegate") for w in words):
        return Member(src, "other", words[-1] if words else "?", type_name, type_kind, bare, start, body)
    if "operator" in words:
        m = Member(src, "method", "operator", type_name, type_kind, bare, start, body)
        fill_signature(m, bare)
        return m
    if "this" in words and "[" in bare:
        return Member(src, "indexer", "this[]", type_name, type_kind, bare, start, body)
    if "(" in bare:
        for m in re.finditer(r"([A-Za-z_]\w*)\s*(<[^()<>]*(?:<[^()<>]*>[^()<>]*)*>)?\s*\(", bare):
            name = m.group(1)
            if name in KEYWORDS:
                continue
            before = [w for w in re.findall(r"[A-Za-z_]\w*", bare[:m.start()]) if w not in MODIFIERS]
            if name == type_name and not before:
                if "static" in bare[:m.start()].split():
                    return None
                member = Member(src, "ctor", name, type_name, type_kind, bare, start, body)
            else:
                member = Member(src, "method", name, type_name, type_kind, bare, start, body)
                ret = re.sub(r"\b(%s)\b" % "|".join(MODIFIERS), "", bare[:m.start()]).strip()
                member.return_type = ret
            fill_signature(member, bare, m.end() - 1)
            return member
        return None
    if body is None:
        return Member(src, "field", words[-1] if words else "?", type_name, type_kind, bare, start, body)
    tokens = [w for w in re.split(r"\s+", bare) if w and w not in MODIFIERS]
    member = Member(src, "property", tokens[-1] if tokens else "?", type_name, type_kind, bare, start, body)
    member.return_type = " ".join(tokens[:-1])
    return member


def fill_signature(member, bare, open_paren=None):
    if open_paren is None:
        open_paren = bare.find("(")
    close = match_close(bare, open_paren)
    member.params = split_params(bare[open_paren + 1:close - 1])


def scan_throws(member, index=None, seen=None):
    """Exceptions the member throws itself. A constructor initializer ": this(...)" is part of
    the constructor, so the constructors it may chain to count as the member itself."""
    if getattr(member, "_scanned", False):
        return
    member._scanned = True
    if member.kind == "ctor" and index is not None and re.search(r"\)\s*:\s*this\s*\(", member.header):
        for other in index["ctor"].get(member.type_name, []):
            if other is not member and other.src is member.src:
                scan_throws(other, index)
                for exc, line in other.throws.items():
                    member.throws.setdefault(exc, line)
                member.unresolved += [u for u in other.unresolved if u not in member.unresolved]
    if not member.body:
        return
    src = member.src
    offset = src.code.find(member.body, member.start)
    body = member.body

    def at(k):
        return src.line_of(offset + k)

    def add(exc, k):
        member.throws.setdefault(exc, at(k))

    for m in re.finditer(r"\bthrow\b", body):
        rest = body[m.end():]
        new = re.match(r"\s+new\s+((?:\w+\s*\.\s*)*\w+)\s*[({<]", rest)
        if new:
            add(re.sub(r"\s", "", new.group(1)).split(".")[-1], m.start())
        else:
            stmt = rest.split(";")[0].strip()
            member.unresolved.append((at(m.start()), "`throw %s`: exception type not resolved." % stmt if stmt
                                      else "`throw;` rethrows an exception from elsewhere."))
    for m in re.finditer(r"\b(\w+Exception)\s*\.\s*(ThrowIf\w*)\s*\(", body):
        cls, method = m.group(1), m.group(2)
        if (cls, method) in GUARDS:
            for exc in GUARDS[(cls, method)]:
                add(exc, m.start())
        elif cls == "ArgumentOutOfRangeException" and method in RANGE_GUARDS:
            add(cls, m.start())
        else:
            member.unresolved.append((at(m.start()), "`%s.%s`: unknown guard helper." % (cls, method)))
    for m in re.finditer(r"\b(\w*Throw\w*)\s*(?:\.\s*(\w+)\s*)?\(", body):
        if re.search(r"Exception\s*\.\s*$", body[:m.start()]):
            continue
        member.unresolved.append((at(m.start()), "`%s`: possible custom throw helper." % m.group(0).rstrip("( ")))


def call_targets(member, index):
    """Repository members called directly by member, as (callee, how resolved)."""
    if not member.body:
        return []
    body = member.body
    found, seen = [], set()

    def keep(callee, how):
        if callee is not member and id(callee) not in seen:
            seen.add(id(callee))
            found.append((callee, how))

    for m in re.finditer(r"\bnew\s+([A-Z]\w*)\s*\(", body):
        for c in index["ctor"].get(m.group(1), []):
            keep(c, "")
    for m in re.finditer(r"\b([A-Z]\w*)\s*\.\s*([A-Z]\w*)\s*[(<]", body):
        for c in index["method"].get(m.group(2), []):
            if c.type_name == m.group(1):
                keep(c, "")
    for m in re.finditer(r"(?<![\w.])(?<!new )([A-Z]\w*)\s*[(<]", body):
        for c in index["method"].get(m.group(1), []):
            if c.type_name == member.type_name:
                keep(c, "")
    for m in re.finditer(r"[(,]\s*([A-Z]\w*)\s*(?=[,)])", body):  # method group passed as a delegate
        for c in index["method"].get(m.group(1), []):
            if c.type_name == member.type_name:
                keep(c, " (passed as a delegate)")
    for m in re.finditer(r"(?<=[\w)\]])\s*\.\s*([A-Z]\w*)\s*[(<]", body):
        callees = index["method"].get(m.group(1), [])
        if len(callees) == 1:
            keep(callees[0], " (matched by name only)")
    return found


MAX_DEPTH = 6  # call chains in a small library rarely go deeper; the limit stops cycles early


def reachable_throws(member, index):
    """Exceptions thrown by repository code the member calls, directly or not (case C
    candidates). Returns {exception: chain of (callee, how)} with the shortest chain, and the
    chains that reach a throw the script cannot resolve."""
    found, unresolved_chains = {}, []
    visited = {id(member)}
    frontier = [(member, [])]
    for _ in range(MAX_DEPTH):
        next_frontier = []
        for current, chain in frontier:
            for callee, how in call_targets(current, index):
                if id(callee) in visited:
                    continue
                visited.add(id(callee))
                scan_throws(callee, index)
                path = chain + [(callee, how)]
                for exc in callee.throws:
                    found.setdefault(exc, path)
                if callee.unresolved:
                    unresolved_chains.append(path)
                next_frontier.append((callee, path))
        frontier = next_frontier
    return found, unresolved_chains


def describe(chain):
    """'calls A (f.cs:3), which' or 'calls A (f.cs:3) -> B (g.cs:8); the last one'."""
    steps = " -> ".join("%s (%s:%d)%s" % (c.label, c.src.display, c.line, how) for c, how in chain)
    return "calls %s, which" % steps if len(chain) == 1 else "calls %s; the last one" % steps


# ---------------------------------------------------------------- phrasings


def load_phrasings(path):
    phrasings = dict(DEFAULT_PHRASINGS)
    if not path:
        return phrasings
    current_list = None
    with open(path, encoding="utf-8") as handle:
        for raw in handle:
            line = raw.rstrip("\n")
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            item = re.match(r"^\s+-\s+(.*)$", line)
            if item and current_list is not None:
                phrasings[current_list].append(yaml_scalar(item.group(1)))
                continue
            pair = re.match(r"^([A-Za-z_]\w*)\s*:\s*(.*)$", line)
            if not pair:
                raise ValueError("%s: cannot read line: %s" % (path, line))
            key, value = pair.group(1), pair.group(2).strip()
            if value == "":
                phrasings[key] = []
                current_list = key
            else:
                phrasings[key] = yaml_scalar(value)
                current_list = None
    return phrasings


def yaml_scalar(value):
    value = value.strip()
    if value.startswith("'") and value.endswith("'") and len(value) >= 2:
        return value[1:-1].replace("''", "'")
    if value.startswith('"') and value.endswith('"') and len(value) >= 2:
        return value[1:-1].replace('\\"', '"').replace("\\\\", "\\")
    return value


def find_phrasings(first_path):
    folder = os.path.abspath(first_path if os.path.isdir(first_path) else os.path.dirname(first_path) or ".")
    while True:
        candidate = os.path.join(folder, ".doc-comments.yaml")
        if os.path.isfile(candidate):
            return candidate
        if os.path.exists(os.path.join(folder, ".git")) or os.path.dirname(folder) == folder:
            return None
        folder = os.path.dirname(folder)


def template_regex(template, type_name=None):
    pieces = []
    for part in re.split(r"(…|\{type\})", norm(template)):
        if part == "…":
            pieces.append(".+?")
        elif part == "{type}":
            pieces.append(r"(?:[\w:]+\.)?" + re.escape(type_name or ""))
        else:
            pieces.append(re.escape(part))
    return re.compile("^" + "".join(pieces) + "$", re.S)


def fits(text, templates, type_name=None):
    if isinstance(templates, str):
        templates = [templates]
    return text is not None and any(template_regex(t, type_name).match(text) for t in templates)


def shown(templates, type_name=""):
    if isinstance(templates, str):
        templates = [templates]
    return " or ".join('"%s"' % t.replace("{type}", type_name) for t in templates)


# ---------------------------------------------------------------- checks


def check(members, enums, phrasings, findings, unresolved, candidates, index):
    for member in members:
        doc = member.doc
        file = member.src.display
        if doc is None:
            continue

        def finding(line, category, text):
            findings.append((file, line, category, member.label, text))

        check_keywords(member, doc, finding)
        forbidden = phrasings.get("exception_forbidden_starts") or []
        for exc, text, line in doc.exceptions:
            if any(text.startswith(f) for f in forbidden):
                finding(line, "Convention", "<exception cref=\"%s\"> starts with \"%s\"; state the condition only."
                        % (exc, text.split()[0]))
        if member.kind in ("type", "other", "field"):
            continue
        scan_throws(member, index)
        own = dict(member.throws)
        cands, deep_unresolved = reachable_throws(member, index)
        for exc in list(cands):
            if exc in own:
                del cands[exc]
        documented = {exc for exc, _, _ in doc.exceptions}
        for exc, chain in sorted(cands.items()):
            note = " It is documented: the report must name the source that confirms it." if exc in documented \
                else " Document it only if a source of intention confirms it."
            candidates.append((file, member.line, member.label, "%s throws %s.%s" % (describe(chain), exc, note)))
        for chain in deep_unresolved:
            candidates.append((file, member.line, member.label,
                               "%s has a throw the script cannot resolve." % describe(chain)))
        if doc.inherit:
            for exc, line in sorted(own.items(), key=lambda kv: kv[1]):
                unresolved.append((file, line, member.label,
                                   "uses <inheritdoc/> and throws %s: check that the inherited comment documents it."
                                   % exc))
            continue
        if doc.summary is None:
            finding(member.line, "Missing", "no <summary>.")
        for line, text in member.unresolved:
            unresolved.append((file, line, member.label, text))
        if member.body is not None:
            for exc, line in sorted(own.items(), key=lambda kv: kv[1]):
                if exc not in documented:
                    finding(member.line, "Missing", "%s is thrown (line %d) but has no <exception>." % (exc, line))
            for exc, _, line in doc.exceptions:
                if exc in own or exc in cands:
                    continue
                if member.unresolved or deep_unresolved:
                    unresolved.append((file, line, member.label,
                                       "documents %s, which no resolved throw matches; check the unresolved throws."
                                       % exc))
                else:
                    finding(line, "Contradiction", "documents %s, which the member does not throw." % exc)
        check_form(member, doc, enums, phrasings, finding)


def check_keywords(member, doc, finding):
    for k, line in enumerate(doc.raw_lines):
        text = re.sub(r"<see\s+langword\s*=\s*\"[^\"]*\"\s*/>", " ", line)
        text = re.sub(r"<c>\s*(null|true|false)\s*</c>", r"\1", text)
        text = re.sub(r"<c>.*?</c>", " ", text)
        text = re.sub(r"\"[^\"]*\"", " ", text)
        for m in re.finditer(r"\b(null|true|false)\b", text):
            finding(doc.first_line + k, "Convention",
                    "write <see langword=\"%s\"/> for %s, not plain text or <c>." % (m.group(1), m.group(1)))


def check_form(member, doc, enums, phrasings, finding):
    kind = member.kind
    if kind == "property":
        body = member.body or ""
        access = "get"
        for m in re.finditer(r"((?:private|protected|internal)\s+)?\b(set|init)\b", body):
            if not m.group(1):
                access = "get_set" if m.group(2) == "set" else "get_init"
        is_bool = (member.return_type or "").strip() == "bool"
        key = ("bool_property_" if is_bool else "property_") + access
        if doc.summary is not None and not fits(doc.summary, phrasings[key]):
            finding(doc.tag_line(r"<summary"), "Convention",
                    "<summary> does not follow %s." % shown(phrasings[key]))
    if kind == "ctor":
        key = "constructor_struct" if "struct" in member.type_kind else "constructor_class"
        if doc.summary is not None and not fits(doc.summary, phrasings[key], member.type_name):
            finding(doc.tag_line(r"<summary"), "Convention",
                    "<summary> does not follow %s." % shown(phrasings[key], member.type_name))
    if kind in ("ctor", "method"):
        for p in member.params:
            text = doc.params.get(p["name"])
            if text is None:
                finding(member.line, "Missing", "no <param name=\"%s\">." % p["name"])
                continue
            line = doc.tag_line(r'<param\s+name\s*=\s*"%s"' % re.escape(p["name"]))
            ptype = p["type"].rstrip("?")
            key = None
            if "out" in p["mods"]:
                key = "out_param"
            elif ptype == "bool":
                key = "bool_param"
            elif ptype in enums:
                key = "enum_param"
            if key and not fits(text, phrasings[key]):
                finding(line, "Convention", "<param name=\"%s\"> does not follow %s." % (p["name"], shown(phrasings[key])))
        for name in doc.params:
            if name not in {p["name"] for p in member.params}:
                finding(doc.tag_line(r'<param\s+name\s*=\s*"%s"' % re.escape(name)), "Contradiction",
                        "<param name=\"%s\"> names no parameter." % name)
    if kind == "method":
        ret = (member.return_type or "").strip()
        if ret and ret != "void":
            if doc.returns is None:
                finding(member.line, "Missing", "no <returns>.")
            elif ret == "bool" and not fits(doc.returns, phrasings["bool_return"]):
                finding(doc.tag_line(r"<returns"), "Convention",
                        "<returns> does not follow %s." % shown(phrasings["bool_return"]))


# ---------------------------------------------------------------- main


def collect(paths):
    files = []
    for path in paths:
        if os.path.isdir(path):
            for root, dirs, names in os.walk(path):
                dirs[:] = sorted(d for d in dirs if d not in ("bin", "obj", ".git", "node_modules"))
                files += [os.path.join(root, n) for n in sorted(names) if n.endswith(".cs")]
        elif path.endswith(".cs") and os.path.isfile(path):
            files.append(path)
        else:
            raise ValueError("not a .cs file or a folder: %s" % path)
    return files


def main(argv):
    args = list(argv)
    phrasings_path = None
    if "--phrasings" in args:
        k = args.index("--phrasings")
        if k + 1 >= len(args):
            print("--phrasings needs a file", file=sys.stderr)
            return 2
        phrasings_path = args[k + 1]
        del args[k:k + 2]
    if not args or any(a.startswith("-") for a in args):
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        return 2
    try:
        files = collect(args)
        phrasings_path = phrasings_path or find_phrasings(args[0])
        phrasings = load_phrasings(phrasings_path)
    except (OSError, ValueError) as error:
        print("error: %s" % error, file=sys.stderr)
        return 2
    base = os.path.abspath(args[0] if os.path.isdir(args[0]) else os.path.dirname(args[0]) or ".")

    members, enums = [], set()
    index = {"ctor": {}, "method": {}}
    for path in files:
        try:
            src = Source(path, os.path.relpath(os.path.abspath(path), base))
        except (OSError, UnicodeDecodeError) as error:
            print("error: cannot read %s: %s" % (path, error), file=sys.stderr)
            return 2
        for m in TYPE_RE.finditer(src.code):
            type_kind, type_name = re.sub(r"\s+", " ", m.group(1)), m.group(2)
            if type_kind == "enum":
                enums.add(type_name)
            type_member = Member(src, "type", type_name, type_name, type_kind, m.group(0),
                                 src.starts[src.line_of(m.start()) - 1], None)
            members.append(type_member)
            stop = find_at_depth0(src.code, m.end(), ("{", ";"))
            if stop < len(src.code) and src.code[stop] == "{" and type_kind != "enum":
                end = match_close(src.code, stop)
                parsed = []
                parse_type_body(src, type_name, type_kind, stop + 1, end - 1, parsed)
                members += parsed
                for p in parsed:
                    if p.kind == "ctor":
                        index["ctor"].setdefault(p.type_name, []).append(p)
                    elif p.kind == "method":
                        index["method"].setdefault(p.name, []).append(p)

    findings, unresolved, candidates = [], [], []
    check(members, enums, phrasings, findings, unresolved, candidates, index)

    def show(title, rows, width):
        print(title)
        if not rows:
            print("  (none)")
        for row in sorted(set(rows), key=lambda r: (r[0], r[1]) + tuple(r[2:])):
            where = "%s:%d" % (row[0], row[1])
            print("  " + "  ".join([where.ljust(width)] + [str(c) for c in row[2:]]))

    width = max([len("%s:%d" % (r[0], r[1])) for r in findings + unresolved + candidates] or [0])
    print("Phrasings: %s" % (phrasings_path or "English (built in)"))
    show("Findings", findings, width)
    show("Unresolved (check by reading the code)", unresolved, width)
    show("Case C candidates (document only with a source of intention)", candidates, width)
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
