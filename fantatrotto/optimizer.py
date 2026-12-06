"""Formazione ottimale sotto budget (zaino 0/1 su xFP)."""
from __future__ import annotations

from .forecast import Pronostico


def formazione_ottimale(pronostici: list[Pronostico], budget: float, n: int,
                        max_per_corsa: int | None = None) -> tuple[list[Pronostico], float]:
    """Sceglie esattamente n cavalli che massimizzano xFP con costo <= budget.

    Programmazione dinamica su crediti interi (prezzi arrotondati a 0,5).
    `pronostici` può contenere cavalli di corse diverse.
    """
    scala = 2
    items = [(round(p.prezzo * scala), p) for p in pronostici]
    B = int(budget * scala)
    NEG = float("-inf")
    # dp[k][b] = (valore, scelta)
    dp = [[(NEG, ()) for _ in range(B + 1)] for _ in range(n + 1)]
    dp[0][0] = (0.0, ())
    for idx, (costo, p) in enumerate(items):
        for k in range(n, 0, -1):
            for b in range(B, costo - 1, -1):
                prec_val, prec_sel = dp[k - 1][b - costo]
                if prec_val == NEG:
                    continue
                cand = prec_val + p.xfp
                if cand > dp[k][b][0]:
                    dp[k][b] = (cand, prec_sel + (idx,))
    best_val, best_sel = max(dp[n], key=lambda x: x[0])
    if best_val == NEG:
        return [], 0.0
    scelti = [items[i][1] for i in best_sel]
    return scelti, round(best_val, 2)


def capitano_consigliato(scelti: list[Pronostico]) -> tuple[Pronostico, Pronostico | None]:
    """Capitano = massimo xFP; 'coraggioso' = miglior Sorpresa tra gli scelti."""
    cap = max(scelti, key=lambda p: p.xfp)
    sorprese = [p for p in scelti if "Sorpresa" in p.etichetta and p is not cap]
    return cap, (max(sorprese, key=lambda p: p.xfp) if sorprese else None)
