---
name: firmasett-valider-epostliste
tittel: Valider en e-postliste
description: Inntil 100 adresser per kall: syntaks, domenet svarer, rolleadresse, fridomene, engangsdomene, kjent hos oss. Rydd før utsendelse.
kategori: datakvalitet
vanskelighet: enkel
koblinger: [Claude, ChatGPT, Claude Code, CSV]
utfall: vaske og fylle CRM
forfatter: Firmasett
eksempler:
  - Valider disse 30 adressene før nyhetsbrevet
  - Hvilke av disse er rolleadresser?
relaterte: [finn-epost-fra-navn, sjekk-crm-mot-firmasett]
---
# Valider en e-postliste

1. `valider_epost(eposter=[…])`, maks 100 per kall. 1 berikelse per adresse.
2. Del i fire bunker: **send** (vurdering «gyldig (kjent)» eller «trolig gyldig», ikke rolleadresse), **send med forbehold** (rolleadresse, går til postmottak), **valider mer** (ukjent), **fjern** (ugyldig, engangsdomene).
3. Fridomener (gmail o.l.) er gyldige, men er privatadresser: ikke markedsføring dit uten samtykke.
4. Vis tabellen og tallene. Tilby CSV.

Vi probe-r ikke SMTP. «Kjent» er sterkeste signal: vi har sett adressen i bruk på en nettside, i register eller fra andre kunder.
