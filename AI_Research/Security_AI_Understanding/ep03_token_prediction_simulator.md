# ep03_token_prediction_simulator.py

[Python-Skript öffnen / Open Python script](ep03_token_prediction_simulator.py)

## Deutsch

### Wie KI Text Stück für Stück erzeugt

**Lernziel:** Erklären Sie, was ein Token ist und wie ein Sprachmodell aus dem vorhandenen Text das nächste Textstück auswählt. Unterscheiden Sie davon ein GAN: Dort erzeugt ein Teil Beispiele, ein anderer bewertet sie.

**Beim Ausführen:** Das Skript zeigt mit einfachen Regeln, wie ein Modell das nächste Wort oder Wortstück auswählt und was mehr Zufall daran ändert. Es zeigt auch, warum zusätzlicher Text die Antwort beeinflussen kann. Zum Schluss spielen zwei vereinfachte Komponenten vor, wie eine künstliche Probe erzeugt und dann bewertet wird. Es wird kein echtes Modell trainiert.

**CompTIA SecAI+ (CY0-001):** Hauptbezug: [1.1 – KI-Verfahren, Training und Prompting](SECAI_PLUS_LERNUEBERSICHT.md#lernziel-1-1).

**Voraussetzungen:** Python 3.10 oder neuer. Keine zusätzlichen Python-Pakete nötig.

**Start:**

```bash
python3 ep03_token_prediction_simulator.py
```

## English

### How AI builds text one piece at a time

**Learning goal:** Explain what a token is and how a language model chooses the next piece of text based on what came before. Contrast that with a GAN, where one part creates samples and another judges them.

**What happens when you run it:** Simple rules show how a model picks the next word or piece of a word and how randomness changes the choice. The demo also shows why extra text can influence an answer. Finally, two simplified components act out how an artificial sample is created and judged. No real model is trained.

**CompTIA SecAI+ (CY0-001):** Primary: [1.1 – AI methods, training, and prompting](SECAI_PLUS_LERNUEBERSICHT.md#lernziel-1-1).

**Requirements:** Python 3.10 or later. No extra Python packages needed.

**Run:**

```bash
python3 ep03_token_prediction_simulator.py
```
