# Beatlab

Oefen-app voor vinyl-dj's: tikken, BPM raden, beatmatchen en tikken op je eigen nummers.
Installeerbaar op je telefoon (PWA) en werkt ook offline.

## Op je telefoon zetten

**iPhone (Safari)**
1. Open de link van de app in Safari.
2. Tik op de deelknop (vierkantje met pijl omhoog).
3. Kies **Zet op beginscherm** en tik op **Voeg toe**.

**Android (Chrome)**
1. Open de link van de app in Chrome.
2. Tik op **Installeren** in de balk van de app, of via het menu (drie puntjes) op **App installeren**.

## Tips
- Gebruik je bluetooth-oortjes? Tik bovenaan op **Vertraging** en kalibreer eerst.
- Geen geluid op een iPhone? Zet de stil-schakelaar uit en het volume omhoog.

## Nieuwe versie uitbrengen
Verhoog `VERSIE` in `sw.js`, anders blijven telefoons de oude offline kopie gebruiken.

## Geluid
De metronoom kan klikken of een kick spelen. Er zijn twee kicks: `sounds/kick.wav` (kort en droog) en `sounds/kick-808.wav` (lange, diepe 808-boem). Beide zijn speciaal voor Beatlab gemaakt met `tools/maak-kick.py` (gesynthetiseerd, geen samples van derden), dus vrij te gebruiken, ook in een betaalde versie.
