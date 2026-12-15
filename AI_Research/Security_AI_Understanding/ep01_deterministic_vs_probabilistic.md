# ep01_deterministic_vs_probabilistic.py

[Python-Skript öffnen / Open Python script](ep01_deterministic_vs_probabilistic.py)

## Deutsch

### Warum dieselbe Frage verschiedene Antworten liefern kann

Das Skript berechnet für denselben Text mehrmals einen digitalen Fingerabdruck. Der bleibt jedes Mal gleich. Danach simuliert das Skript eine KI, indem es aus vorbereiteten Antworten auswählt. Es probiert drei Stufen für den Zufall aus (die sogenannte Temperatur) und zählt, wie viele verschiedene Antworten auf jeder Stufe vorkommen. So sieht man, warum ein einzelner Test bei einer KI nicht alle möglichen Antworten abdeckt.

**Voraussetzungen:** Python 3.10 oder neuer. Keine zusätzlichen Python-Pakete nötig.

**Start:**

```bash
python3 ep01_deterministic_vs_probabilistic.py
```

## English

### Why the same question can get different answers

The script computes a digital fingerprint for the same text several times. It stays the same every time. Next, the script simulates an AI by picking from preset answers. It tries three levels of randomness (known as temperature) and counts how many different answers appear at each level. This shows why one test cannot cover every possible AI response.

**Requirements:** Python 3.10 or later. No extra Python packages needed.

**Run:**

```bash
python3 ep01_deterministic_vs_probabilistic.py
```
