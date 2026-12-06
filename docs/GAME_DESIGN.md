# FantaTrotto – Game Design Document (v0.1)

> Fantasy game gratuito sulle corse al trotto italiane ed estere.
> Ogni utente è il proprietario di una **scuderia virtuale**: sceglie cavalli, guidatori, allenatori e uno "sponsor" (proprietario/allevamento reale) e fa punti con i **risultati reali** delle corse.
> Ispirazione: fantacalcio (rosa + mercato + leghe) e fantasy tennis (scelte legate al tabellone del torneo/settimana, chip speciali, prezzi dinamici).

---

## 1. Principi di design

1. **Si gioca sulla settimana ippica** (lun–dom), non sulla singola corsa: tante riunioni ogni giorno, il turno settimanale tiene il gioco gestibile.
2. **Fondamentali visibili**: ogni scelta mostra prestazioni precedenti, record, guidatore, allenatore, proprietario, partenza, distanza, pista.
3. **Il motore suggerisce, l'utente decide**: per ogni partente il gioco calcola % vittoria, % piazzato, punti attesi e "valore" rispetto al prezzo.
4. **Niente soldi veri**: è un gioco di abilità gratuito. Nessun collegamento a scommesse. (In Italia un concorso con premi in denaro richiede autorizzazioni ADM: restiamo fuori da quel perimetro.)

---

## 2. Modalità di gioco

### 2.1 Stagione – "La mia Scuderia" (stile fantacalcio)

| Elemento | Regola |
|---|---|
| Budget iniziale | **500 crediti** |
| Rosa | **10 cavalli** (min. 2 di 2–3 anni "giovani", max 3 esteri), **3 guidatori**, **2 allenatori**, **1 sponsor** (proprietario o allevamento) |
| Formazione settimanale | **5 cavalli titolari** + 3 panchina, **2 guidatori**, **1 allenatore**, sponsor fisso |
| Capitano | 1 cavallo titolare → punti **x2**. Vice-capitano x1,5 se il capitano non corre |
| Mercato | **2 cambi gratuiti** a settimana (accumulabili fino a 4). Ogni cambio extra: **−4 punti** |
| Panchina | Se un titolare non corre nella settimana o viene ritirato, entra automaticamente il primo panchinaro che corre |
| Leghe | Pubblica (classifica generale) + leghe private con codice invito. Opzionale: scontri diretti settimanali |

### 2.2 Giornata – "Smash Day" (stile fantasy tennis, gioco secco)

Per i grandi eventi (Gran Premi, Derby, Lotteria di Agnano, Prix d'Amérique, Elitlopp…) o per la corsa TQQ del giorno.

- Budget **100 crediti**, nessuna rosa fissa.
- Scegli **4 cavalli + 1 guidatore** tra i partenti della giornata/convegno.
- Prezzi più alti per i favoriti, bassi per gli outsider → la scelta è sempre un compromesso.
- Classifica del singolo evento + classifica "Smash Tour" che somma i migliori 10 eventi dell'anno.

### 2.3 Pronostico TQQ (gioco di previsione, a punti)

Sulla corsa Tris/Quartè/Quinté del giorno l'utente indica l'ordine d'arrivo (solo punti, nessuna giocata):

| Esito | Punti |
|---|---|
| Vincente indovinato | 5 |
| Ogni cavallo nei primi 3 (ordine qualsiasi) | 2 |
| Tris in ordine | +15 |
| Quartè in ordine | +30 |
| Quinté in ordine | +60 |

---

## 3. Calendario e scadenze

- **Turno = settimana** da lunedì 00:00 a domenica 23:59 (ora italiana).
- **Lock a scorrimento**: ogni cavallo si blocca all'orario della **propria corsa**. Fino ad allora può essere sostituito (utile con i ritiri dell'ultima ora).
- Guidatori, allenatori e capitano si bloccano alla **prima corsa della settimana** in cui sono coinvolti.
- **Settimane Gran Premio**: se nella settimana c'è un Gruppo I, il turno è marcato ★ e vale doppio per la classifica mensile.
- **Circuiti**: Italia (tutti gli ippodromi di trotto) + Estero (Francia, Svezia, altri Paesi selezionati). Un cavallo estero fa punti solo nelle corse del circuito coperto dai dati.

---

## 4. Punteggi

### 4.1 Cavallo (per ogni corsa disputata nella settimana)

**Punti base per piazzamento**

| 1° | 2° | 3° | 4° | 5° | 6° | 7° | 8°+ classificato |
|---|---|---|---|---|---|---|---|
| 25 | 18 | 14 | 10 | 8 | 6 | 4 | 2 |

**Moltiplicatore categoria** (si applica ai punti base)

| Categoria | x |
|---|---|
| Gruppo I | 2,0 |
| Gruppo II | 1,6 |
| Gruppo III / Listed | 1,3 |
| Corsa Tris/TQQ / Super Tris | 1,15 |
| Condizionata / Handicap | 1,0 |
| Reclamare / Amatori-Gentlemen | 0,8 |

**Bonus**

| Evento | Punti |
|---|---|
| Vittoria a quota ≥ 10 | +8 |
| Vittoria a quota ≥ 20 | +15 (non cumulabile col precedente) |
| Nei primi 3 a quota ≥ 10 | +4 |
| Miglior tempo al km della corsa | +3 |
| Nuovo record personale | +4 |
| Vittoria partendo da penalità (nastri, +20 m / +40 m) | +3 / +5 |
| Montepremi vinto | +1 ogni 1.000 € (max +15 per corsa) |

**Malus**

| Evento | Punti |
|---|---|
| Rottura con squalifica | −8 |
| Distanziato / non classificato | −4 |
| Ritirato dopo la dichiarazione partenti | 0 (sostituzione automatica) |

### 4.2 Guidatore (somma di tutte le corse della settimana, su qualsiasi cavallo)

| Evento | Punti |
|---|---|
| Vittoria | +6 |
| 2° / 3° | +3 / +2 |
| Vittoria in Gran Premio (Gruppo I-II) | +10 extra |
| Tripletta nella stessa riunione | +5 |
| Squalifica per rottura del cavallo guidato | −2 |
| Sanzione/sospensione dei commissari | −5 |

### 4.3 Allenatore

| Evento | Punti |
|---|---|
| Vittoria di un cavallo allenato | +4 |
| Piazzato (2°–3°) | +2 |
| Vincitori ≥ 30% su almeno 5 partenti nella settimana | +5 |
| Vittoria al debutto o al rientro dopo > 60 giorni | +5 |

### 4.4 Sponsor (proprietario / allevamento)

- +3 per ogni vittoria di un cavallo di proprietà (o allevato, se sponsor-allevamento).
- +4 per **doppietta in rapporto di scuderia** (stesso proprietario 1° e 2°).
- Lo sponsor si può cambiare solo 2 volte a stagione.

### 4.5 Chip speciali

| Chip | Effetto | Disponibilità |
|---|---|---|
| **Frustino d'Oro** | Capitano x3 | 1 al mese |
| **Sulky Libero** | Cambi illimitati per una settimana | 2 a stagione |
| **Jolly Estero** | Cavalli esteri x2 per la settimana | 1 a stagione |
| **Assicurazione Rottura** | Annulla tutti i malus rottura della settimana | 1 al mese |
| **Panchina Attiva** | Anche i 3 panchinari fanno punti | 1 a stagione |

---

## 5. Prezzi e plusvalenze

- **Prezzo iniziale** (cavallo, 4–25 crediti) proporzionale al **Rating Scuderia (0–100)**:
  - 40% guadagni ultimi 12 mesi (scala log)
  - 30% miglior riduzione chilometrica recente, normalizzata per distanza
  - 30% percentuale di piazzamenti ultimi 10 start
- Guidatori 5–20 crediti (in base a % vittorie 90 gg), allenatori 4–15, sponsor 3–12.
- **Variazione settimanale**: `Δprezzo = clamp( (punti_reali − punti_attesi) / 10 , −1,5 , +1,5 )`. Chi rende più del previsto si apprezza: vendere al momento giusto è parte del gioco.

---

## 6. Motore pronostici – "Indice Forma Trotto" (IFT)

Per ogni partente il motore produce: **% vittoria, % piazzato, punti fantasy attesi (xFP), valore (xFP/prezzo), rischio rottura** e un'etichetta.

### 6.1 Fondamentali considerati

| Fattore | Come si misura | Peso indicativo |
|---|---|---|
| **Forma recente** | Ultimi 5 piazzamenti, pesi decrescenti (1; 0,7; 0,5; 0,35; 0,25); rottura = peggior risultato | 22% |
| **Velocità** | Miglior riduzione km ultimi 6 mesi, per fascia di distanza (miglio ≤1700 m, media 1800–2200, lunga ≥2300) | 20% |
| **Classe** | Guadagni ultimi 12 mesi e livello delle corse disputate rispetto a quella odierna | 14% |
| **Guidatore** | % vittorie ultimi 90 gg, % sull'ippodromo, precedenti con il cavallo | 14% |
| **Allenatore** | % vittorie ultimi 30 gg ("forma della scuderia") | 8% |
| **Partenza e posizione** | Autostart: numero di steccato (corda favorita); nastri: metri di penalità | 8% |
| **Affinità** | Risultati su distanza, pista e tipo di partenza di oggi | 6% |
| **Freschezza** | Giorni dall'ultima corsa (ideale 10–30) | 4% |
| **Affidabilità** | % corse con rottura → penalità e "rischio" | 4% |

Dati extra quando disponibili: sferratura/ferri, paraocchi, cambio guidatore (top driver che "sale" su un cavallo = segnale), sesso ed età.

### 6.2 Dal punteggio alle percentuali

1. Ogni fattore viene normalizzato (z-score) **all'interno della corsa**.
2. Punteggio `S = Σ peso × fattore`.
3. **P(vittoria) = softmax(S / T)** con temperatura T calibrata sullo storico.
4. **P(piazzato)** con la formula di Harville (probabilità di arrivare 2°/3° condizionate).
5. Se è disponibile la **quota** (fissa o totalizzatore), la probabilità implicita del mercato (togliendo il margine) si fonde con il modello: `P = 0,6·mercato + 0,4·modello`. Senza quota si usa solo il modello.
6. **xFP** = Σ P(posizione) × punti posizione × moltiplicatore + bonus attesi − P(rottura) × 8.

### 6.3 Etichette e suggerimenti

| Etichetta | Condizione |
|---|---|
| 🏆 **Favorito** | P(vittoria) più alta della corsa e ≥ 30% |
| 💎 **Valore** | xFP/prezzo nel top 20% della settimana |
| ⚡ **Sorpresa** | P(vittoria) del modello > 1,5 × probabilità implicita della quota |
| ⚠️ **Rischio** | Rottura in ≥ 25% degli ultimi start |
| ⛔ **Evita** | xFP sotto il 25° percentile e prezzo alto |

Suggerimenti automatici:
- **Formazione ottimale** sotto budget (problema dello zaino su xFP).
- **Capitano consigliato** = massimo xFP; **capitano coraggioso** = miglior "Sorpresa".
- **Differenziale**: cavalli con xFP alto e scelti da < 10% degli utenti.
- Scheda cavallo con perché del pronostico ("vince il 40% con questo guidatore", "a corda in autostart", "3 rotture negli ultimi 6").

---

## 7. Schede (cosa vede l'utente)

- **Cavallo**: nome, età, sesso, padre/madre, proprietario, allevatore, allenatore, guidatore abituale, record (es. 1.11.5), guadagni, ultimi 10 start (data, ippodromo, distanza, partenza, posto, tempo, guidatore, quota), grafico forma, prezzo e storico prezzo.
- **Guidatore / Allenatore**: vittorie e % per periodo, ippodromi migliori, cavalli in rosa/allenati partenti questa settimana.
- **Corsa**: categoria, distanza, partenza, montepremi, partenti con IFT, % vittoria, % piazzato, quota.

---

## 8. Fonti dati

| Fonte | Contenuto | Note |
|---|---|---|
| **Trottoweb** (MASAF – Direzione ippica) | Programmi, risultati, prestazioni, disciplinari dei Gran Premi | Verificare termini d'uso prima di automatizzare la raccolta |
| **Ippodromi Snai** (San Siro trotto, Montecatini) | Programmi ufficiali e arrivi in PDF con quote, tempi parziali, moduli TQQ | PDF pubblici: parser dedicato |
| **Francia** – LeTrot / PMU | Programmi e risultati, incluse sferrature | Circuito estero |
| **Svezia** – Svensk Travsport | Programmi e risultati | Circuito estero |
| Siti scommesse (SNAI, ecc.) | Solo riferimento per tipologie di gioco e quote | Non integrare link di gioco |

MVP: dati inseriti tramite **CSV/JSON** (`data/`), così il gioco funziona anche senza scraper. Poi importatori per fonte, ciascuno nel proprio modulo.

---

## 9. Architettura (repository GitHub)

```
fantatrotto/
├── docs/GAME_DESIGN.md        # questo documento
├── fantatrotto/
│   ├── models.py              # Cavallo, Guidatore, Corsa, Partente, Risultato
│   ├── scoring.py             # punteggi fantasy (sezione 4)
│   ├── forecast.py            # IFT, % vittoria/piazzato, xFP (sezione 6)
│   ├── optimizer.py           # formazione ottimale sotto budget
│   └── cli.py                 # comandi da terminale
├── data/sample_week.json      # settimana di esempio (dati inventati)
└── tests/
```

Evoluzione: API (FastAPI) + app web/mobile, GitHub Actions che ogni notte importano i risultati, ricalcolano punti, prezzi e pronostici.

## 10. Roadmap

1. **MVP** – motore punteggi + pronostici da CSV, classifica lega privata (CLI).
2. **v0.2** – importatore programmi/arrivi, calibrazione del modello su 1 stagione di storico (Brier score / log-loss).
3. **v0.3** – web app con schede, formazione e mercato.
4. **v1.0** – modalità Smash Day, Pronostico TQQ, chip, circuito estero.
5. Integrazione con il gioco manageriale "Scuderia Trotto" (stesse anagrafiche).
