#!/usr/bin/env python3
"""Walidator rejestrów bazy ZZSK. Uruchom z katalogu głównego repo: python3 tools/validate.py"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors = []
warnings = []


def load(name):
    path = ROOT / "data" / name
    rows = []
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as e:
            errors.append(f"{name}:{i} nieprawidłowy JSON: {e}")
    ids = [r.get("id") for r in rows]
    for dup in {x for x in ids if ids.count(x) > 1}:
        errors.append(f"{name}: zduplikowane id {dup}")
    if any(not x for x in ids):
        errors.append(f"{name}: rekord bez id")
    return rows


def load_optional(name):
    path = ROOT / "data" / name
    if not path.exists():
        return []
    return load(name)


claims = load("claims.jsonl")
sources = load("sources.jsonl")
hypotheses = load("hypotheses.jsonl")
paradoxes = load("paradoxes.jsonl")
questions = load_optional("questions.jsonl")
source_ids = {s["id"] for s in sources}
claim_ids = {c["id"] for c in claims}
paradox_ids = {p["id"] for p in paradoxes}
hypothesis_ids = {h["id"] for h in hypotheses}

for c in claims:
    for s in c.get("sources", []):
        if s not in source_ids:
            errors.append(f"{c['id']}: źródło {s} nie istnieje w sources.jsonl")
    if not c.get("sources"):
        errors.append(f"{c['id']}: brak źródeł")
    if c.get("area") not in range(1, 11):
        errors.append(f"{c['id']}: area poza 1-10")
    if c.get("certainty") not in {"high", "moderate", "low", "very_low"}:
        errors.append(f"{c['id']}: nieprawidłowa certainty")
    if c.get("claim_en") is None:
        warnings.append(f"{c['id']}: claim_en do uzupełnienia")

for p in paradoxes:
    for s in p.get("sources", []):
        if s not in source_ids:
            errors.append(f"{p['id']}: źródło {s} nie istnieje w sources.jsonl")

for h in hypotheses:
    for ref in h.get("supporting", []) + h.get("contradicting", []):
        if ref not in claim_ids:
            errors.append(f"{h['id']}: twierdzenie {ref} nie istnieje w claims.jsonl")
    for ref in h.get("explains", []) + h.get("fails_to_explain", []):
        if ref not in paradox_ids:
            errors.append(f"{h['id']}: paradoks {ref} nie istnieje w paradoxes.jsonl")

for s in sources:
    if not s.get("url") and not s.get("doi"):
        warnings.append(f"{s['id']}: brak url i doi")
    if s.get("study_type") is None:
        warnings.append(f"{s['id']}: study_type do ustalenia")

for q in questions:
    if q.get("area") not in range(1, 11):
        errors.append(f"{q['id']}: area poza 1-10")
    if q.get("status") not in {"open", "answered", "dropped"}:
        errors.append(f"{q['id']}: nieprawidłowy status")
    for s in q.get("data_sources", []):
        if s not in source_ids:
            errors.append(f"{q['id']}: źródło {s} nie istnieje w sources.jsonl")
    for ref in q.get("relates_claims", []):
        if ref not in claim_ids:
            errors.append(f"{q['id']}: twierdzenie {ref} nie istnieje w claims.jsonl")
    for ref in q.get("relates_hypotheses", []):
        if ref not in hypothesis_ids:
            errors.append(f"{q['id']}: hipoteza {ref} nie istnieje w hypotheses.jsonl")
    for ref in q.get("relates_paradoxes", []):
        if ref not in paradox_ids:
            errors.append(f"{q['id']}: paradoks {ref} nie istnieje w paradoxes.jsonl")

print(f"claims={len(claims)} sources={len(sources)} hypotheses={len(hypotheses)} paradoxes={len(paradoxes)} questions={len(questions)}")
for w in warnings:
    print(f"WARN {w}")
for e in errors:
    print(f"ERROR {e}")
print("OK" if not errors else f"BŁĘDY: {len(errors)}")
sys.exit(1 if errors else 0)
