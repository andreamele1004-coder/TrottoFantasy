"""Genera data/sample_week.json con cavalli e persone INVENTATI (solo per test)."""
import json
import random
from pathlib import Path

random.seed(7)
CAVALLI = ["Aurora del Sesana", "Bufera Jet", "Cometa Bi", "Dardo Rosso", "Eclisse Gar",
           "Falco Mago", "Gioiello Sm", "Lampo di Toscana", "Mistral Fi", "Nebbia d'Oro",
           "Orione Ok", "Pepita Wise", "Quasar Lux", "Rubino Prav", "Saetta Grif",
           "Tornado Ics", "Uragano Dei", "Vento di Pistoia"]
GUIDATORI = [("G. Rossi", .22), ("M. Bianchi", .17), ("L. Verdi", .12), ("A. Neri", .09),
             ("F. Gallo", .14), ("S. Conti", .07), ("D. Ferri", .19), ("P. Greco", .11)]
ALLENATORI = [("All. Santini", .20), ("All. Bruno", .12), ("All. Moretti", .08), ("All. Fontana", .15)]
PROPRIETARI = ["Scuderia Collina", "Allevamento Arno", "Scuderia Cupola", "Stall Nord"]
IPPODROMI = ["Montecatini", "Firenze", "Milano", "Napoli", "Vincennes"]


def storico():
    out = []
    for i in range(random.randint(4, 8)):
        rott = random.random() < 0.15
        dist = random.choice([1600, 1640, 2060, 2100, 2640])
        out.append({
            "data": f"2026-{11 - i // 4:02d}-{random.randint(1, 28):02d}",
            "ippodromo": random.choice(IPPODROMI),
            "distanza": dist,
            "partenza": random.choice(["autostart", "nastri"]),
            "posto": None if rott else random.randint(1, 10),
            "riduzione_km": None if rott else round(random.uniform(70.5, 75.5), 1),
            "guidatore": random.choice(GUIDATORI)[0],
            "rottura": rott,
        })
    return out


def corsa(cid, nome, cat, dist, part, premio, nomi, data, ipp):
    partenti = []
    for n, c in enumerate(nomi, start=1):
        g, gp = random.choice(GUIDATORI)
        a, ap = random.choice(ALLENATORI)
        partenti.append({
            "numero": n, "cavallo": c, "eta": random.randint(4, 9), "guidatore": g,
            "allenatore": a, "proprietario": random.choice(PROPRIETARI),
            "prezzo": round(random.uniform(5, 22) * 2) / 2,
            "estero": ipp == "Vincennes",
            "penalita_m": random.choice([0, 0, 20]) if part == "nastri" else 0,
            "quota": round(random.uniform(1.8, 30), 2),
            "guadagni_12m": random.randint(5000, 180000),
            "giorni_ultima_corsa": random.randint(7, 60),
            "guidatore_pct_vittorie": gp, "allenatore_pct_vittorie": ap,
            "storico": storico(),
        })
    return {"id": cid, "data": data, "ippodromo": ipp, "nome": nome, "categoria": cat,
            "distanza": dist, "partenza": part, "montepremi": premio, "partenti": partenti}


corse = [
    corsa("MON-01", "Premio Esempio (TQQ)", "tris", 2060, "nastri", 12100, CAVALLI[:9],
          "2026-12-10", "Montecatini"),
    corsa("FIR-01", "Gran Premio Esempio", "gruppo2", 1640, "autostart", 66000, CAVALLI[9:],
          "2026-12-13", "Firenze"),
]
risultati = []
for c in corse:
    ordine = random.sample(c["partenti"], len(c["partenti"]))
    for posto, p in enumerate(ordine, start=1):
        rott = random.random() < 0.1
        risultati.append({
            "corsa_id": c["id"], "cavallo": p["cavallo"], "posto": None if rott else posto,
            "quota": p["quota"], "rottura": rott, "miglior_tempo_corsa": posto == 1 and not rott,
            "record_personale": random.random() < 0.15,
            "premio_vinto": 0 if rott else [0.45, 0.2, 0.12, 0.08, 0.05][posto - 1] * c["montepremi"] if posto <= 5 else 0,
            "penalita_m": p["penalita_m"],
        })

out = Path(__file__).resolve().parents[1] / "data" / "sample_week.json"
out.parent.mkdir(exist_ok=True)
out.write_text(json.dumps({"nota": "Dati INVENTATI per test, non reali.", "corse": corse,
                           "risultati": risultati}, ensure_ascii=False, indent=2), encoding="utf-8")
print("Scritto", out)
