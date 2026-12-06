"""Motore pronostici: Indice Forma Trotto (IFT).

Per ogni partente calcola % vittoria, % piazzato (top 3), punti fantasy attesi
(xFP), valore (xFP/prezzo), rischio rottura ed etichetta.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from itertools import permutations

from .models import Corsa, Partente
from .scoring import MOLTIPLICATORE_CATEGORIA, PUNTI_CLASSIFICATO, PUNTI_POSTO, MALUS_ROTTURA

PESI = {
    "forma": 0.22,
    "velocita": 0.20,
    "classe": 0.14,
    "guidatore": 0.14,
    "allenatore": 0.08,
    "partenza": 0.08,
    "affinita": 0.06,
    "freschezza": 0.04,
    "affidabilita": 0.04,
}
PESI_FORMA = [1.0, 0.7, 0.5, 0.35, 0.25]
TEMPERATURA = 0.55      # da calibrare sullo storico
PESO_MERCATO = 0.6      # fusione con la quota quando disponibile


@dataclass
class Pronostico:
    numero: int
    cavallo: str
    guidatore: str
    prezzo: float
    ift: float
    p_vittoria: float
    p_piazzato: float
    rischio_rottura: float
    xfp: float
    valore: float
    etichetta: str = ""
    motivi: list[str] | None = None


# ---------- fattori grezzi ----------

def _forma(p: Partente) -> float:
    ultimi = p.storico[:5]
    if not ultimi:
        return 0.0
    tot, pesi = 0.0, 0.0
    for prest, w in zip(ultimi, PESI_FORMA):
        valore = 0.0 if (prest.rottura or prest.posto is None) else max(0.0, (10 - prest.posto) / 9)
        tot += w * valore
        pesi += w
    return tot / pesi


def _fascia(distanza: int) -> str:
    if distanza <= 1700:
        return "miglio"
    if distanza <= 2200:
        return "media"
    return "lunga"


def _velocita(p: Partente, corsa: Corsa) -> float:
    """Miglior riduzione km nella stessa fascia di distanza (più basso = meglio)."""
    fascia = _fascia(corsa.distanza)
    tempi = [s.riduzione_km for s in p.storico if s.riduzione_km and _fascia(s.distanza) == fascia]
    tempi = tempi or [s.riduzione_km for s in p.storico if s.riduzione_km]
    return -min(tempi) if tempi else -80.0


def _classe(p: Partente) -> float:
    return math.log1p(p.guadagni_12m)


def _partenza(p: Partente, corsa: Corsa) -> float:
    if corsa.partenza == "autostart":
        return -0.15 * (p.numero - 1) if p.numero <= 8 else -1.5   # seconda fila penalizzata
    return -p.penalita_m / 20


def _affinita(p: Partente, corsa: Corsa) -> float:
    simili = [s for s in p.storico
              if s.partenza == corsa.partenza and _fascia(s.distanza) == _fascia(corsa.distanza)]
    if not simili:
        return 0.0
    buoni = sum(1 for s in simili if s.posto and s.posto <= 3)
    return buoni / len(simili)


def _freschezza(p: Partente) -> float:
    g = p.giorni_ultima_corsa
    if 10 <= g <= 30:
        return 1.0
    return max(0.0, 1 - abs(g - 20) / 60)


def tasso_rotture(p: Partente) -> float:
    if not p.storico:
        return 0.15
    return sum(1 for s in p.storico if s.rottura) / len(p.storico)


def _fattori(p: Partente, corsa: Corsa) -> dict[str, float]:
    return {
        "forma": _forma(p),
        "velocita": _velocita(p, corsa),
        "classe": _classe(p),
        "guidatore": p.guidatore_pct_vittorie,
        "allenatore": p.allenatore_pct_vittorie,
        "partenza": _partenza(p, corsa),
        "affinita": _affinita(p, corsa),
        "freschezza": _freschezza(p),
        "affidabilita": -tasso_rotture(p),
    }


def _zscore(valori: list[float]) -> list[float]:
    m = sum(valori) / len(valori)
    sd = math.sqrt(sum((v - m) ** 2 for v in valori) / len(valori)) or 1.0
    return [(v - m) / sd for v in valori]


def _softmax(x: list[float], t: float) -> list[float]:
    mx = max(x)
    e = [math.exp((v - mx) / t) for v in x]
    s = sum(e)
    return [v / s for v in e]


def prob_posizioni(pw: list[float], fino_a: int = 3) -> list[list[float]]:
    """Harville: P[i][k] = probabilità che il cavallo i arrivi in posizione k+1."""
    n = len(pw)
    k_max = min(fino_a, n)
    P = [[0.0] * k_max for _ in range(n)]
    for ordine in permutations(range(n), k_max):
        prob, rimasto = 1.0, 1.0
        for idx in ordine:
            prob *= pw[idx] / rimasto
            rimasto -= pw[idx]
            if rimasto <= 1e-12:
                break
        for k, idx in enumerate(ordine):
            P[idx][k] += prob
    return P


def pronostica(corsa: Corsa) -> list[Pronostico]:
    partenti = corsa.partenti
    grezzi = [_fattori(p, corsa) for p in partenti]
    norm = {f: _zscore([g[f] for g in grezzi]) for f in PESI}
    ift = [sum(PESI[f] * norm[f][i] for f in PESI) for i in range(len(partenti))]
    p_mod = _softmax(ift, TEMPERATURA)

    # fusione con il mercato (quote → probabilità implicite senza margine)
    if all(p.quota for p in partenti):
        impl = [1 / p.quota for p in partenti]
        s = sum(impl)
        impl = [v / s for v in impl]
        pw = [PESO_MERCATO * m + (1 - PESO_MERCATO) * q for m, q in zip(impl, p_mod)]
    else:
        impl = None
        pw = p_mod

    # Harville esatto (primi 3 posti) fino a 12 partenti, oltre approssimazione grezza
    P = prob_posizioni(pw, 3) if len(pw) <= 12 else [[v, v, v] for v in pw]
    molt = MOLTIPLICATORE_CATEGORIA.get(corsa.categoria, 1.0)

    out: list[Pronostico] = []
    for i, p in enumerate(partenti):
        rischio = tasso_rotture(p)
        p_top3 = sum(P[i])
        attesi_podio = sum(P[i][k] * PUNTI_POSTO[k + 1] for k in range(len(P[i])))
        p_resto = max(0.0, 1 - p_top3 - rischio)
        xfp = (1 - rischio) * (attesi_podio * molt + p_resto * 5 * molt) + rischio * MALUS_ROTTURA
        motivi = []
        g = grezzi[i]
        if g["forma"] > 0.6:
            motivi.append("in gran forma negli ultimi start")
        if p.guidatore_pct_vittorie >= 0.18:
            motivi.append(f"guidatore al {p.guidatore_pct_vittorie:.0%} di vittorie")
        if corsa.partenza == "autostart" and p.numero <= 2:
            motivi.append("numero di partenza favorevole (corda)")
        if p.penalita_m:
            motivi.append(f"parte con {p.penalita_m} m di penalità")
        if rischio >= 0.25:
            motivi.append(f"rotture nel {rischio:.0%} delle corse")
        out.append(Pronostico(
            numero=p.numero, cavallo=p.cavallo, guidatore=p.guidatore, prezzo=p.prezzo,
            ift=round(ift[i], 3), p_vittoria=pw[i], p_piazzato=min(p_top3, 1.0),
            rischio_rottura=rischio, xfp=round(xfp, 2), valore=round(xfp / p.prezzo, 3),
            motivi=motivi,
        ))

    # etichette
    top = max(out, key=lambda x: x.p_vittoria)
    for i, pr in enumerate(out):
        if pr is top and pr.p_vittoria >= 0.30:
            pr.etichetta = "🏆 Favorito"
        elif (impl and partenti[i].quota >= 8 and pr.p_vittoria >= 0.08
              and p_mod[i] > 1.5 * impl[i]):
            pr.etichetta = "⚡ Sorpresa"
        elif pr.rischio_rottura >= 0.25:
            pr.etichetta = "⚠️ Rischio"
    valori = sorted(x.valore for x in out)
    soglia = valori[int(len(valori) * 0.8)] if len(valori) >= 5 else max(valori)
    for pr in out:
        if not pr.etichetta and pr.valore >= soglia:
            pr.etichetta = "💎 Valore"
    return sorted(out, key=lambda x: -x.p_vittoria)
