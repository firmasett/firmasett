---
name: firmasett-moteforberedelse
tittel: Møteforberedelse på to minutter
description: Alt om selskapet og lederen før møtet: hva de gjør, hvordan de ligger an, hvem som bestemmer, hvordan de fakturerer, og hva du bør spørre om.
kategori: research
vanskelighet: enkel
koblinger: [Claude, ChatGPT, Claude Code]
utfall: forberede møter og konto
forfatter: Firmasett
eksempler:
  - Jeg skal møte Lerøy Seafood klokka to. Hva bør jeg vite?
  - Lag et møtenotat om orgnr 923609016
relaterte: [finn-kontakt, kjede-og-konsern]
---
# Møteforberedelse på to minutter

1. Finn orgnr (`sok_selskaper(q=navn, antall=3)` om nødvendig) og `berik_selskap`. 1 berikelse.
2. Skriv notatet i denne rekkefølgen, kort:
   - **Selskapet:** navn, bransje, kommune, stiftet, ansatte, avdelinger, konsern/kjede og morselskap, `formaal`/`beskrivelse` i én setning.
   - **Økonomi:** omsetning, driftsresultat, årsresultat, egenkapital, kundefordringer og andel. Trend får du ikke; si «siste regnskap (år)».
   - **Hvem:** daglig leder (med e-post og grad, LinkedIn hvis vi har), styreleder, regnskapsfører, revisor, lederens andre selskaper.
   - **Hvordan de fakturerer:** kundetype, betaling, fakturasignaler, anslått utestående/kunder/fakturaer (merk at det er anslag), regnskapssystem/inkassoselskap hvis kjent.
   - **Tre spørsmål til møtet** utledet av tallene (høy fordringsandel → «hvordan følger dere opp forfalte fakturaer?»).
3. Tilby mobil til daglig leder hvis `har_mobil` (1 poeng), og LinkedIn-lenken.

Ikke finn på ting som ikke står i svaret. Si «ukjent» der feltet er tomt.
