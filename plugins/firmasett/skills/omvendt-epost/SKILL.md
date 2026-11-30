---
name: firmasett-omvendt-epost
tittel: Hvem er denne e-posten?
description: Fra e-postadresse eller domene til selskap, regnskap, bransje og daglig leder. For innkommende leads og innboksen.
kategori: identitet
vanskelighet: enkel
koblinger: [Claude, ChatGPT, n8n, Make]
utfall: kvalifisere innkommende leads
forfatter: Firmasett
eksempler:
  - Hvem er kari@jaerenregnskap.no og hvor stort er selskapet?
  - Slå opp disse ti domenene og gi meg bransje og omsetning
relaterte: [innkommende-lead-berikelse, finn-kontakt]
---
# Hvem er denne e-posten?

`omvendt_epost(epost=…)` eller `omvendt_epost(domene=…)`. Svar: hele selskapsbildet + `treff` (daglig leders adresse / selskapets domene). Fridomener gir `ikke_funnet` (gratis): si at det er en privatadresse.

Presenter: Selskap, orgnr, bransje, kommune, ansatte, omsetning, daglig leder, om adressen er lederens egen. For lead-kvalifisering: legg til `kundetype` og `utestaende_anslag` hvis det er relevant for brukerens produkt.

Flere adresser: ett kall per adresse (1 berikelse hver ved treff).
