# 🐎 FantaTrotto

Fantasy game gratuito sulle corse al **trotto** italiane ed estere: costruisci la tua scuderia virtuale con cavalli, guidatori, allenatori e uno sponsor reali e fai punti con i risultati veri. Un motore di pronostici ti mostra **% vittoria, % piazzato, punti attesi e valore** di ogni partente.

📘 Regolamento completo: [`docs/GAME_DESIGN.md`](docs/GAME_DESIGN.md)

## Modalità
- **La mia Scuderia** – stagione, 500 crediti, rosa di 10 cavalli + 3 guidatori + 2 allenatori + sponsor, formazione e mercato settimanali, capitano x2, chip speciali.
- **Smash Day** – gioco secco sui grandi eventi: 100 crediti, 4 cavalli + 1 guidatore.
- **Pronostico TQQ** – indovina l'ordine d'arrivo della corsa Tris/Quartè/Quinté (solo punti).

## Avvio rapido
```bash
python scripts/genera_esempio.py            # crea dati di ESEMPIO (inventati)
python -m fantatrotto.cli pronostici data/sample_week.json
python -m fantatrotto.cli formazione data/sample_week.json --budget 60 --n 5
python -m fantatrotto.cli punteggi data/sample_week.json
python -m pytest -q
```
Requisiti: Python 3.10+, nessuna libreria esterna (pytest solo per i test).

## Struttura
| Modulo | Cosa fa |
|---|---|
| `fantatrotto/models.py` | Cavallo/Partente, Prestazione, Corsa, Risultato |
| `fantatrotto/scoring.py` | Punteggi fantasy di cavalli, guidatori, allenatori, sponsor |
| `fantatrotto/forecast.py` | Indice Forma Trotto → % vittoria (softmax), % piazzato (Harville), xFP, etichette |
| `fantatrotto/optimizer.py` | Formazione ottimale sotto budget + capitano consigliato |
| `fantatrotto/io.py` | Caricamento dati JSON |

## Dati
I dati in `data/` sono **inventati** a scopo di test. Per i dati reali sono previsti importatori dedicati (Trottoweb/MASAF, programmi e arrivi degli ippodromi, circuiti esteri): verificare sempre i termini d'uso delle fonti.

## Avvertenza
Gioco gratuito di abilità, senza denaro reale e senza collegamenti a scommesse.
