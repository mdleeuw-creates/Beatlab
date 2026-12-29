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

## Beatlab Pro (eenmalig €4,99)
Gratis: Tikken (alle levels), BPM raden 1-3, Beatmatchen 1. Pro: de rest plus Eigen nummer.
Welke levels gratis zijn staat in `BEATLAB_GRATIS` in `pro.js`. De verkooppagina is `pro.html`.

Pro aanzetten:
1. Activeer het Stripe-account (bedrijfs- en bankgegevens) en zet iDEAL aan. We gebruiken een gewone betaallink, geen Managed Payments, want daar werkt iDEAL niet mee (december 2026). De verkoper regelt dus zelf de btw.
2. Maak een product "Beatlab Pro", eenmalig €4,99 **inclusief** btw, belastingcode `txcd_10202000` (downloadbare software, persoonlijk gebruik).
3. Maak er een **Payment Link** van. Kies bij "Na betaling": doorsturen naar
   `https://<jouw-adres>/?pro=<JOUWCODE>`, bijvoorbeeld `https://mdleeuw-creates.github.io/Beatlab/?pro=BEAT-XXXX-XXXX`.
4. Controleer of naam, adres, e-mail en KvK-nummer op `pro.html` kloppen. Stripe eist die voor iDEAL.
5. Zet de betaallink in `pro.js` bij `link`, verhoog `VERSIE` in `sw.js` en push naar main.

De ontgrendelcode zelf staat niet in de repo, alleen de hash (zie de uitleg bovenin `pro.js`).
Let op: iedereen met de code kan Pro aanzetten. Dat is bewust simpel gehouden; wordt de code gedeeld, maak dan een nieuwe code en pas de hash en de Stripe-link aan.

## Eigen domein
1. Koop het domein bij een registrar (bijvoorbeeld TransIP of Versio).
2. GitHub: Settings > Pages > Custom domain, vul het domein in en zet **Enforce HTTPS** aan. GitHub maakt dan een `CNAME`-bestand in de repo.
3. Bij de registrar, DNS:
   - Hoofddomein (`beatlab.nl`): vier A-records naar 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - `www`: CNAME naar `mdleeuw-creates.github.io`
4. Pas daarna de doorstuur-link in Stripe aan naar het nieuwe adres.

Let op: voortgang en Pro worden per adres bewaard. Wie de app al op het oude adres gebruikt, begint op het nieuwe adres opnieuw. Zet het domein dus vóór de verkoop live.
