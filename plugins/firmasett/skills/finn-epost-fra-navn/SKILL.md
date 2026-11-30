---
name: firmasett-finn-epost-fra-navn
tittel: Finn e-post fra navn og domene
description: E-postadresse for hvem som helst på et firmadomene: kjent adresse hvis personen er daglig leder, ellers domenets bekreftede mønster med alternativer. Valider før bruk.
kategori: berikelse
vanskelighet: enkel
koblinger: [Claude, ChatGPT, Claude Code, CSV]
utfall: få bekreftet e-post og mobil
forfatter: Firmasett
eksempler:
  - Hva er trolig e-posten til Ola Hansen hos hydro.com?
  - Gjett adressene til disse fem personene hos firma.no og valider dem
relaterte: [finn-kontakt, valider-epostliste]
---
# Finn e-post fra navn og domene

1. `finn_epost(fornavn, etternavn, domene)`. Svar: `epost`, `grad`, `kilde`, `alternativer`.
2. Tolk graden: A/B = kjent adresse (personen er daglig leder). C = domenets mønster er bekreftet av andre adresser; bruk, men valider. D = vanligste norske mønster uten bekreftelse; valider og vurder alternativene.
3. For grad C/D: `valider_epost([epost, …alternativer])`. Domenet som svarer og ingen rolleadresse → «trolig gyldig». Vi gjør ikke SMTP-probe, så «trolig gyldig» er det beste du får uten å sende.
4. Vis hovedforslag og alternativer med grad. Anbefal å sende til hovedforslaget og ha alternativet klart hvis det spretter.

Flere personer: én `finn_epost` per person (1 berikelse hver), så én `valider_epost` med alle (1 per adresse).
