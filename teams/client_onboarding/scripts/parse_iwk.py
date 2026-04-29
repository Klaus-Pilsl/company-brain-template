#!/usr/bin/env python3
"""
IWK Excel Parser — Company Brain Template
Liest eine ausgefüllte IWK-Excel-Datei (SUCCESS 21 Individuelles Wachstumskonzept)
und erzeugt ein strukturiertes Markdown-Kundenprofil.

Usage:
    python3 parse_iwk.py <pfad_zur_excel>
    python3 parse_iwk.py <pfad_zur_excel> <output_verzeichnis>

Output:
    <output_verzeichnis>/<client_id>/profile.md
    Stdout: client_id=<id> und output=<pfad>
"""

import re
import sys
from datetime import datetime
from pathlib import Path

try:
    import openpyxl
except ImportError:
    print("ERROR: openpyxl nicht installiert. Bitte ausführen: pip install openpyxl")
    sys.exit(1)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def safe(cell):
    """Gibt den Zellwert bereinigt zurück oder None."""
    if cell is None:
        return None
    v = cell.value
    if v is None:
        return None
    if isinstance(v, str):
        v = v.strip()
        return v or None
    return v


def to_client_id(firma):
    """Firma-Name → URL-sicherer Bezeichner (lowercase, underscores)."""
    if not firma:
        return "unbekannt"
    s = str(firma).lower()
    for old, new in [("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")]:
        s = s.replace(old, new)
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")


# ---------------------------------------------------------------------------
# Sheet-Parser
# ---------------------------------------------------------------------------

def parse_allgemein(ws):
    keys = [
        "name", "firma", "berater", "datum_erstgespraech",
        "gruendung_vor_jahren", "fuehrt_firma_seit", "branche",
        "mitarbeiter_anzahl", "geschaeftsleitung_anzahl",
        "marketing_vertrieb_anzahl", "eigentumsverhaeltnisse",
    ]
    return {key: safe(ws.cell(row=i + 2, column=2)) for i, key in enumerate(keys)}


def parse_disg(ws, sheet_name):
    person = sheet_name[5:].strip()
    r = 48
    adaptiv    = {k: safe(ws.cell(row=r, column=c)) for k, c in zip("DISG", [31, 32, 33, 34])}
    natuerlich = {k: safe(ws.cell(row=r, column=c)) for k, c in zip("DISG", [37, 38, 39, 40])}
    dominant   = max(adaptiv, key=lambda k: float(adaptiv[k] or 0))
    return {"person": person, "adaptiv": adaptiv, "natuerlich": natuerlich, "dominant": dominant}


_MINDSET_AUSWERTUNG = [
    (17,  60,  "Starkes Wachstums-Mindset"),
    (61,  89,  "Wachstums-Mindset mit einigen fixen Ideen"),
    (90,  129, "Fix-Mindset mit einigen Wachstums-Ideen"),
    (130, 170, "Starkes Fix-Mindset"),
]


def parse_mindset(ws):
    fragen, total = [], 0
    for row in range(6, 23):
        frage = safe(ws.cell(row=row, column=1))
        score = safe(ws.cell(row=row, column=2))
        if frage:
            fragen.append({"frage": frage, "score": score})
            if isinstance(score, (int, float)):
                total += score
    auswertung = next(
        (t for lo, hi, t in _MINDSET_AUSWERTUNG if lo <= total <= hi), "—"
    )
    return {"fragen": fragen, "summe": total, "auswertung": auswertung}


def _parse_rows(ws, start_row, end_row=None):
    name = safe(ws.cell(row=1, column=2)) or ws.title
    fragen, score_raw = [], None
    max_row = end_row or ws.max_row
    for row in range(start_row, max_row + 1):
        frage = safe(ws.cell(row=row, column=1))
        if frage is not None and "Gut zu wissen" in str(frage):
            break
        rating_raw = safe(ws.cell(row=row, column=4))
        rating = int(round(float(rating_raw))) if isinstance(rating_raw, (int, float)) else None
        if rating is not None and (rating > 10 or frage is None):
            score_raw = rating
            continue
        if frage is None:
            continue
        kommentar = safe(ws.cell(row=row, column=2))
        fragen.append({
            "frage": str(frage),
            "kommentar": kommentar,
            "rating": rating if rating and 1 <= rating <= 10 else None,
        })
    return name, fragen, score_raw


def parse_bereich(ws):
    name, fragen, score_raw = _parse_rows(ws, start_row=2)
    return {"name": name, "fragen": fragen, "score_raw": score_raw}


def parse_fuehrung(ws):
    sub_ranges = [
        ("Führung", 5, 14),
        ("Wachstums-System", 15, 15),
        ("Wachstums-Mindset", 16, 16),
    ]
    bereiche = []
    for name, start, end in sub_ranges:
        _, fragen, score_raw = _parse_rows(ws, start_row=start, end_row=end)
        bereiche.append({"name": name, "fragen": fragen, "score_raw": score_raw})
    return bereiche


def parse_lzw(ws):
    def pair(row):
        return {"ist": safe(ws.cell(row=row, column=2)), "potential": safe(ws.cell(row=row, column=3))}
    return {
        "interessenten_pro_jahr": pair(4), "abschlussquote": pair(5),
        "umsatz_pro_kunde_pro_jahr": pair(7), "deckungsbeitrag_prozent": pair(9),
        "empfehlungsrate": pair(11), "kundenbindungsdauer": pair(13),
    }


def parse_iwk(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    out = {"meta": {}, "disg": [], "mindset": {}, "bereiche": [], "lzw": {}}
    if "Allgemein" in wb.sheetnames:
        out["meta"] = parse_allgemein(wb["Allgemein"])
    for sn in wb.sheetnames:
        if sn.startswith("DISG "):
            out["disg"].append(parse_disg(wb[sn], sn))
    if "W-Mindset" in wb.sheetnames:
        out["mindset"] = parse_mindset(wb["W-Mindset"])
    for sn in ["1 DNA der Firma", "2. Unternehmer", "3 Kunde", "4 Mitarbeiter"]:
        if sn in wb.sheetnames:
            out["bereiche"].append(parse_bereich(wb[sn]))
    if "5-7 Führung" in wb.sheetnames:
        out["bereiche"].extend(parse_fuehrung(wb["5-7 Führung"]))
    if "LZW" in wb.sheetnames:
        out["lzw"] = parse_lzw(wb["LZW"])
    return out


# ---------------------------------------------------------------------------
# Markdown-Generator
# ---------------------------------------------------------------------------

_META_LABELS = {
    "name": "Ansprechpartner", "firma": "Firma", "berater": "Berater",
    "datum_erstgespraech": "Erstgespräch", "gruendung_vor_jahren": "Gründung vor Jahren",
    "fuehrt_firma_seit": "Führt Firma seit", "branche": "Branche",
    "mitarbeiter_anzahl": "Mitarbeiter", "geschaeftsleitung_anzahl": "Geschäftsleitung",
    "marketing_vertrieb_anzahl": "Marketing/Vertrieb", "eigentumsverhaeltnisse": "Eigentumsverhältnisse",
}

_LZW_LABELS = {
    "interessenten_pro_jahr": "Interessenten/Jahr", "abschlussquote": "Abschlussquote",
    "umsatz_pro_kunde_pro_jahr": "Umsatz/Kunde/Jahr", "deckungsbeitrag_prozent": "Deckungsbeitrag %",
    "empfehlungsrate": "Empfehlungsrate", "kundenbindungsdauer": "Kundenbindungsdauer",
}


def to_markdown(data):
    meta = data["meta"]
    client_id = to_client_id(meta.get("firma"))
    today = datetime.today().strftime("%Y-%m-%d")
    L = []
    def ln(s=""): L.append(s)
    def trow(*cells): L.append("| " + " | ".join(str(c or "—") for c in cells) + " |")
    def thead(*cells):
        trow(*cells)
        L.append("|" + "|".join("---" for _ in cells) + "|")

    ln(f"# Kundenprofil: {meta.get('firma') or 'Unbekannt'}")
    ln(); ln(f"*ID: {client_id} | Onboarding: {today} | Berater: {meta.get('berater') or '—'}*")
    ln(); ln("---"); ln()

    ln("## 1. Stammdaten"); ln()
    thead("Feld", "Wert")
    for key, label in _META_LABELS.items():
        trow(label, meta.get(key))
    ln()

    if data["disg"]:
        ln("## 2. DISG-Persönlichkeitsprofile"); ln()
        for d in data["disg"]:
            ln(f"### {d['person']} — Dominanter Stil: **{d['dominant']}**"); ln()
            ln("**Adaptiv:** " + "  |  ".join(f"{k}: {v or '—'}" for k, v in d["adaptiv"].items()))
            ln(); ln("**Natürlich:** " + "  |  ".join(f"{k}: {v or '—'}" for k, v in d["natuerlich"].items()))
            ln()

    if data["mindset"]:
        ms = data["mindset"]
        ln("## 3. Wachstums-Mindset"); ln()
        ln(f"**Score:** {ms.get('summe', '—')} / 170 — **{ms.get('auswertung', '—')}**"); ln()

    if data["bereiche"]:
        ln("## 4. Unternehmensbereiche"); ln()
        for b in data["bereiche"]:
            ln(f"### {b.get('name', '—')} (Score: {b.get('score_raw') or '—'})"); ln()
            if b.get("fragen"):
                thead("Frage", "Rating", "Kommentar")
                for f in b["fragen"]:
                    trow(str(f.get("frage") or "").replace("|", "/"),
                         f.get("rating") or "—",
                         str(f.get("kommentar") or "").replace("|", "/"))
                ln()

    if data["lzw"]:
        ln("## 5. Leistungsziele & Wachstumspotenzial (LZW)"); ln()
        thead("Kennzahl", "IST", "Potenzial")
        for key, label in _LZW_LABELS.items():
            v = data["lzw"].get(key, {})
            trow(label, v.get("ist") if isinstance(v, dict) else None,
                 v.get("potential") if isinstance(v, dict) else None)
        ln()

    return client_id, "\n".join(L)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 parse_iwk.py <pfad_zur_excel> [output_verzeichnis]")
        sys.exit(1)
    excel_path  = sys.argv[1]
    output_base = sys.argv[2] if len(sys.argv) > 2 else "teams/client_onboarding/data"
    print(f"Lese IWK-Datei: {excel_path}")
    data = parse_iwk(excel_path)
    client_id, md = to_markdown(data)
    output_path = Path(output_base) / client_id / "profile.md"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(md, encoding="utf-8")
    print(f"client_id={client_id}")
    print(f"output={output_path}")
