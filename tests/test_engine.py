from pathlib import Path

from fantatrotto.forecast import pronostica, prob_posizioni
from fantatrotto.io import carica_settimana
from fantatrotto.models import Risultato
from fantatrotto.optimizer import formazione_ottimale
from fantatrotto.scoring import punti_cavallo

DATA = Path(__file__).resolve().parents[1] / "data" / "sample_week.json"


def test_punti_vittoria_gruppo1_sorpresa():
    r = Risultato("X", "Test", posto=1, quota=12, miglior_tempo_corsa=True, premio_vinto=45000)
    # 25*2 + 8 (quota>=10) + 3 (tempo) + 15 (premio, max)
    assert punti_cavallo(r, "gruppo1") == 76


def test_malus():
    assert punti_cavallo(Risultato("X", "T", posto=None, rottura=True), "tris") == -8
    assert punti_cavallo(Risultato("X", "T", posto=None), "tris") == -4


def test_harville_somma_a_uno():
    pw = [0.4, 0.3, 0.2, 0.1]
    P = prob_posizioni(pw, 3)
    for k in range(3):
        assert abs(sum(row[k] for row in P) - 1) < 1e-9
    assert abs(P[0][0] - 0.4) < 1e-9


def test_pronostici_e_formazione():
    corse, _ = carica_settimana(DATA)
    for c in corse:
        pr = pronostica(c)
        assert abs(sum(p.p_vittoria for p in pr) - 1) < 1e-6
        assert all(0 <= p.p_piazzato <= 1 for p in pr)
    tutti = [p for c in corse for p in pronostica(c)]
    scelti, _ = formazione_ottimale(tutti, budget=60, n=5)
    assert len(scelti) == 5
    assert sum(p.prezzo for p in scelti) <= 60
