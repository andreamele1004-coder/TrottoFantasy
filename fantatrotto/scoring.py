"""Punteggi fantasy (GAME_DESIGN.md, sezione 4)."""
from __future__ import annotations

from .models import Risultato

PUNTI_POSTO = {1: 25, 2: 18, 3: 14, 4: 10, 5: 8, 6: 6, 7: 4}
PUNTI_CLASSIFICATO = 2

MOLTIPLICATORE_CATEGORIA = {
    "gruppo1": 2.0,
    "gruppo2": 1.6,
    "gruppo3": 1.3,
    "listed": 1.3,
    "tris": 1.15,
    "condizionata": 1.0,
    "handicap": 1.0,
    "reclamare": 0.8,
    "amatori": 0.8,
}

MALUS_ROTTURA = -8
MALUS_NON_CLASSIFICATO = -4


def punti_base(posto: int | None) -> int:
    if posto is None:
        return 0
    return PUNTI_POSTO.get(posto, PUNTI_CLASSIFICATO)


def punti_cavallo(r: Risultato, categoria: str) -> float:
    """Punti di un cavallo in una singola corsa."""
    if r.rottura:
        return MALUS_ROTTURA
    if r.posto is None:
        return MALUS_NON_CLASSIFICATO

    molt = MOLTIPLICATORE_CATEGORIA.get(categoria, 1.0)
    punti = punti_base(r.posto) * molt

    # Bonus sorpresa (quota)
    if r.quota:
        if r.posto == 1 and r.quota >= 20:
            punti += 15
        elif r.posto == 1 and r.quota >= 10:
            punti += 8
        elif r.posto <= 3 and r.quota >= 10:
            punti += 4

    if r.miglior_tempo_corsa:
        punti += 3
    if r.record_personale:
        punti += 4
    if r.posto == 1 and r.penalita_m >= 40:
        punti += 5
    elif r.posto == 1 and r.penalita_m >= 20:
        punti += 3

    punti += min(r.premio_vinto // 1000, 15)
    return round(punti, 2)


def punti_guidatore(posti: list[int | None], gran_premio: list[bool] | None = None,
                    rotture: int = 0, sanzioni: int = 0, tripletta: bool = False) -> float:
    """Somma settimanale di un guidatore."""
    gran_premio = gran_premio or [False] * len(posti)
    punti = 0.0
    for posto, gp in zip(posti, gran_premio):
        if posto == 1:
            punti += 6 + (10 if gp else 0)
        elif posto == 2:
            punti += 3
        elif posto == 3:
            punti += 2
    punti += 5 if tripletta else 0
    punti -= 2 * rotture + 5 * sanzioni
    return punti


def punti_allenatore(posti: list[int | None], debutti_vincenti: int = 0) -> float:
    vittorie = sum(1 for p in posti if p == 1)
    piazzati = sum(1 for p in posti if p in (2, 3))
    punti = 4 * vittorie + 2 * piazzati + 5 * debutti_vincenti
    if len(posti) >= 5 and vittorie / len(posti) >= 0.30:
        punti += 5
    return punti


def punti_sponsor(vittorie: int, doppiette_scuderia: int = 0) -> int:
    return 3 * vittorie + 4 * doppiette_scuderia
