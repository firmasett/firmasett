---
name: firmasett-hubspot
tittel: HubSpot: vask og fyll kontakter og selskaper
description: Eksporter fra HubSpot, sjekk og berik med Firmasett, importer fs_-kolonnene som egenskaper. Med egenskapsliste og mapping.
kategori: integrasjon
vanskelighet: middels
koblinger: [HubSpot, Claude Code, CSV]
utfall: vaske og fylle CRM
forfatter: Firmasett
eksempler:
  - Fyll inn omsetning og daglig leder på alle selskapene i HubSpot
  - Finn kontakter i HubSpot som ikke lenger er daglig leder
relaterte: [sjekk-crm-mot-firmasett, berik-liste-orgnr, pipedrive-utfyll]
---
# HubSpot: vask og fyll

## Forberedelse i HubSpot
Opprett egenskaper på Selskap: `fs_orgnr`, `fs_bransje`, `fs_ansatte`, `fs_omsetning`, `fs_kundetype`, `fs_utestaende_anslag`, `fs_daglig_leder`, `fs_dl_epost`, `fs_dl_epost_grad`, `fs_fakturasignaler`. På Kontakt: `fs_treff`, `fs_epost_status`, `fs_beste_epost`.

## Selskaper
1. Eksporter selskaper med Record ID, navn, domene, og orgnr hvis dere har det.
2. `firmasett sjekk selskaper.csv --ut selskaper-sjekket.csv` (finner orgnr via domene eller navn) → så `firmasett berik-fil selskaper-sjekket.csv --kolonne fs_orgnr --ut selskaper-beriket.csv`.
3. Importer på Record ID; map `fs_`-kolonnene til egenskapene.

## Kontakter
1. Eksporter kontakter med Record ID, fornavn, etternavn, e-post, telefon, tilknyttet selskap-domene.
2. Legg til en kolonne `navn` (fornavn + etternavn) og `domene`. `firmasett sjekk kontakter.csv --ut kontakter-sjekket.csv`.
3. Importer `fs_treff`, `fs_epost_status`, `fs_beste_epost`. Lag en liste «fs_treff = selskap og navn finnes» = kontakt som ikke er daglig leder lenger; lag en arbeidsflyt som oppretter ny kontakt fra `fs_daglig_leder` + `fs_beste_epost`.

## Fortløpende
HubSpot-arbeidsflyt «Send webhook» til n8n/Make → `POST /v1/berik/person` → oppdater egenskaper. Nøkkel i `Authorization`-hodet.
