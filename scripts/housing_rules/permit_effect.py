"""permit_effect.py — what each permit does to housing, READ BY A MODEL, as a lookup.

Replaces the regex classifier (permit_role.classify / net_units, now scripts/superseded/housing_rules__permit_role.py) as the source of a permit's housing
role. The answers were produced once and stored as evidence (data/derived/permit_effect_evidence_*.json):
Jev (TypeSafe) read every permit; Claude Sonnet 5 read the 5,773 that needed reasoning (Jev said
creates / demolishes / subpermit, any units, or confidence < 0.8). Numbered -REV/-DEF children take
their parent from the permit number. Nothing here calls a model; re-reading is a deliberate, versioned
re-run (scripts/llm_permit_effect.py), never a side effect of a build.

Role vocabulary is v4's (event_classifications.housing_role) so the build can switch sources without
touching anything downstream.
"""
import functools
import hashlib
import json
import re
from pathlib import Path

_DERIVED = Path(__file__).resolve().parents[2] / "data/derived"
EVIDENCE = _DERIVED / "permit_effect_evidence_2026-09-26_hcd.json"
# DECLARED SUPPLEMENTS (2026-12-02, John: "Use Accela dates"): readings of permits the base file never saw because
# they are in no CPRA file -- permits issued after the last CPRA production, known from their Accela CapDetail page.
# Same question, same HCD definitions, same model; the record read is the CapDetail page shaped as a CPRA row. A
# supplement ADDS permits only: a permit the base file already read keeps the base reading (asserted in _load). A new
# reading is a new row here, never an edit of an old file.
SUPPLEMENTS = (
    _DERIVED / "permit_effect_evidence_2026-12-02_accela.json",
)
ROLE = {"creates": "new_unit", "alters": "alteration", "demolishes": "demolition",
        "subpermit": "subsidiary", "not_housing": "non_housing", "unclear": "ambiguous"}
_CHILD = re.compile(r"-(REV|DEF)\d+$")


def _files():
    return (EVIDENCE, *(p for p in SUPPLEMENTS if p.exists()))


@functools.lru_cache(maxsize=1)
def _load():
    out = {r["permit"]: r for r in json.loads(EVIDENCE.read_text())}
    for sup in _files()[1:]:
        rows = json.loads(sup.read_text())
        clash = [r["permit"] for r in rows if r["permit"] in out]
        assert not clash, f"{sup.name} re-reads permits the base evidence already read: {clash[:5]}"
        out.update((r["permit"], r) for r in rows)
    return out


def evidence_hash():
    """The classifier identity stamped on every label (ADR-002 staleness): the evidence files' content. With no
    supplement present it is the base file's hash exactly as before; each supplement extends it."""
    files = _files()
    if len(files) == 1:
        return "permit_effect@" + hashlib.sha256(EVIDENCE.read_bytes()).hexdigest()[:12]
    h = hashlib.sha256()
    for f in files:
        h.update(hashlib.sha256(f.read_bytes()).digest())
    return "permit_effect@" + h.hexdigest()[:12] + f"+{len(files) - 1}"


def permit_effect(permit):
    """-> (role, is_master, net_units, note) for one permit, or None if the permit was never read.

    Sonnet's answer wins where it exists (it counts and cites); otherwise Jev's category, with units
    only when Jev's range is exact (0/1/2). A 'creates' answer with no usable count is 'ambiguous',
    never a guessed number."""
    r = _load().get(permit)
    if r is None:
        return None
    child = bool(_CHILD.search(permit))
    if r.get("sonnet_effect"):
        role = ROLE.get(r["sonnet_effect"], "ambiguous")
        nu = int(r.get("dwellings_created") or 0)   # GROSS, per HCD: removals are reported separately
        removed = int(r.get("dwellings_removed") or 0)
        note = (f"sonnet: {r.get('reason') or ''}"[:280] + (f" | removed {removed}" if removed else ""))
    else:
        role = ROLE.get(r["jev_effect"], "ambiguous")
        nu = {"0": 0, "1": 1, "2": 2}.get(r.get("jev_units_bucket"))
        note = f"jev {r['jev_effect']} conf={r.get('jev_confidence')}"
    if role == "new_unit" and not nu:
        role, nu = "ambiguous", None
    if role != "new_unit":
        nu = 0 if role in ("alteration", "demolition", "non_housing", "subsidiary") else nu
    is_master = int(role == "new_unit" and not child)
    return role, is_master, nu, note
