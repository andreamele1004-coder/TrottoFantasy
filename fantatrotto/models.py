"""Modelli dati di FantaTrotto."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Prestazione:
    """Una corsa passata di un cavallo."""
    data: str
    ippodromo: str
    distanza: int
    partenza: str            # "autostart" | "nastri"
    posto: Optional[int]     # None = rottura/squalificato/non classificato
    riduzione_km: Optional[float] = None   # secondi al km, es. 72.5 = 1.12.5
    guidatore: str = ""
    rottura: bool = False


@dataclass
class Partente:
    numero: int
    cavallo: str
    eta: int
    guidatore: str
    allenatore: str
    proprietario: str
    prezzo: float
    estero: bool = False
    penalita_m: int = 0                  # metri di penalità (partenza a nastri)
    quota: Optional[float] = None
    guadagni_12m: float = 0.0
    giorni_ultima_corsa: int = 21
    guidatore_pct_vittorie: float = 0.10  # ultimi 90 gg
    allenatore_pct_vittorie: float = 0.10 # ultimi 30 gg
    storico: list[Prestazione] = field(default_factory=list)


@dataclass
class Corsa:
    id: str
    data: str
    ippodromo: str
    nome: str
    categoria: str           # vedi scoring.MOLTIPLICATORE_CATEGORIA
    distanza: int
    partenza: str
    montepremi: float
    partenti: list[Partente] = field(default_factory=list)


@dataclass
class Risultato:
    """Esito reale di un partente in una corsa."""
    corsa_id: str
    cavallo: str
    posto: Optional[int]
    quota: Optional[float] = None
    rottura: bool = False
    miglior_tempo_corsa: bool = False
    record_personale: bool = False
    premio_vinto: float = 0.0
    penalita_m: int = 0
