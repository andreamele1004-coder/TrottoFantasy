"""Uso:
    python -m fantatrotto.cli pronostici data/sample_week.json
    python -m fantatrotto.cli formazione data/sample_week.json --budget 60 --n 5
    python -m fantatrotto.cli punteggi data/sample_week.json
"""
from __future__ import annotations

import argparse

from .forecast import pronostica
from .io import carica_settimana
from .optimizer import capitano_consigliato, formazione_ottimale
from .scoring import punti_cavallo


def _pct(x: float) -> str:
    return f"{x * 100:5.1f}%"


def cmd_pronostici(path: str) -> None:
    corse, _ = carica_settimana(path)
    for c in corse:
        print(f"\n=== {c.data} {c.ippodromo} – {c.nome} ({c.categoria}, {c.distanza} m, {c.partenza}) ===")
        print(f"{'N':>2} {'Cavallo':<20} {'Guidatore':<11} {'Prezzo':>6} {'%Vin':>6} {'%Piaz':>6} {'xFP':>6} {'Val':>5}  Etichetta")
        for p in pronostica(c):
            print(f"{p.numero:>2} {p.cavallo:<20} {p.guidatore:<11} {p.prezzo:>6.1f} {_pct(p.p_vittoria)} "
                  f"{_pct(p.p_piazzato)} {p.xfp:>6.1f} {p.valore:>5.2f}  {p.etichetta}")
            if p.motivi:
                print(f"{'':>4}↳ " + "; ".join(p.motivi))


def cmd_formazione(path: str, budget: float, n: int) -> None:
    corse, _ = carica_settimana(path)
    tutti = [p for c in corse for p in pronostica(c)]
    scelti, tot = formazione_ottimale(tutti, budget, n)
    if not scelti:
        print("Nessuna formazione possibile con questo budget.")
        return
    cap, coraggioso = capitano_consigliato(scelti)
    print(f"Formazione consigliata ({n} cavalli, budget {budget}): xFP totale {tot}")
    for p in sorted(scelti, key=lambda x: -x.xfp):
        tag = " (C)" if p is cap else ""
        print(f"  {p.cavallo:<20}{tag:<5} prezzo {p.prezzo:>5.1f}  xFP {p.xfp:>5.1f}  {p.etichetta}")
    print(f"Spesa: {sum(p.prezzo for p in scelti):.1f}")
    if coraggioso:
        print(f"Capitano coraggioso: {coraggioso.cavallo}")


def cmd_punteggi(path: str) -> None:
    corse, risultati = carica_settimana(path)
    cat = {c.id: c.categoria for c in corse}
    for r in sorted(risultati, key=lambda r: (r.corsa_id, r.posto or 99)):
        esito = "rottura" if r.rottura else (f"{r.posto}°" if r.posto else "n.c.")
        print(f"{r.corsa_id}  {r.cavallo:<20} {esito:>8}  {punti_cavallo(r, cat[r.corsa_id]):>6.1f} pt")


def main() -> None:
    ap = argparse.ArgumentParser(prog="fantatrotto")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for nome in ("pronostici", "formazione", "punteggi"):
        s = sub.add_parser(nome)
        s.add_argument("file")
        if nome == "formazione":
            s.add_argument("--budget", type=float, default=60)
            s.add_argument("--n", type=int, default=5)
    a = ap.parse_args()
    if a.cmd == "pronostici":
        cmd_pronostici(a.file)
    elif a.cmd == "formazione":
        cmd_formazione(a.file, a.budget, a.n)
    else:
        cmd_punteggi(a.file)


if __name__ == "__main__":
    main()
