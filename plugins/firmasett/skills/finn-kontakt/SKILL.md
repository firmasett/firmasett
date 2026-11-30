---
name: firmasett-finn-kontakt
tittel: Finn kontaktinfo til daglig leder
description: Fra firmanavn, orgnr eller domene til daglig leders beste e-post, LinkedIn og mobil, med kilde og grad. Mobil hentes bevisst.
kategori: berikelse
vanskelighet: enkel
koblinger: [Claude, ChatGPT, Claude Code]
utfall: få bekreftet e-post og mobil
forfatter: Firmasett
eksempler:
  - Hvem er daglig leder i Jæren Regnskap, og hva er e-posten?
  - Finn kontaktinfo til sjefen i sandneselektriske.no
  - Hent mobilnummeret til daglig leder i orgnr 810034882, det er greit med ett poeng
relaterte: [finn-epost-fra-navn, sok-prospekter, moteforberedelse]
---
# Finn kontaktinfo til daglig leder

1. **Identifiser selskapet.** Orgnr er sikrest. Domene nest. Navn sist (`sok_selskaper(q=navn, antall=3)` og velg riktig; spør hvis to ligner).
2. **Berik personen:** `berik_person(orgnr=…)`. Svar: navn, e-post + kilde + grad, `har_mobil` + `mobil_grad`, LinkedIn, andre selskaper. 1 berikelse.
3. **Vis** e-posten med grad og kilde i klartekst: «kari.nordmann@firma.no (A, navnet i adressen på firma.no)».
4. **Mobil** bare hvis brukeren ber om det eller har sagt at poeng er greit: `finn_mobil(orgnr=…)`. Si kilde og grad. Minn om at SMS krever samtykke.
5. **Ikke daglig leder?** Hvis brukeren spør etter en annen person, svarer `berik_person` `ikke_funnet` med hvem som er daglig leder. Si det, og tilby `finn_epost` (mønster på domenet) for personen brukeren spurte om.

Svar alltid med kilde og grad. Si fra om `epost_alternativer` > 0: «vi kjenner én adresse til, den best rangerte er …».
