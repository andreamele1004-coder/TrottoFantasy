"""Caricamento dati da JSON (formato in data/sample_week.json)."""
from __future__ import annotations

import json
from pathlib import Path

from .models import Corsa, Partente, Prestazione, Risultato


def carica_settimana(path: str | Path) -> tuple[list[Corsa], list[Risultato]]:
    raw = json.loads(Path(path).read_text(encoding="utf-8"))
    corse = []
    for c in raw["corse"]:
        partenti = []
        for p in c.pop("partenti"):
            storico = [Prestazione(**s) for s in p.pop("storico", [])]
            partenti.append(Partente(**p, storico=storico))
        corse.append(Corsa(**c, partenti=partenti))
    risultati = [Risultato(**r) for r in raw.get("risultati", [])]
    return corse, risultati
