---
name: firmasett-pipedrive
tittel: Pipedrive: fyll organisasjoner og personer
description: Eksport, berikelse og import for Pipedrive, med egendefinerte felt og automasjon ved ny organisasjon.
kategori: integrasjon
vanskelighet: middels
koblinger: [Pipedrive, Claude Code, CSV]
utfall: vaske og fylle CRM
forfatter: Firmasett
eksempler:
  - Legg på regnskap og daglig leder på organisasjonene i Pipedrive
relaterte: [hubspot-vask-og-utfyll, sjekk-crm-mot-firmasett]
---
# Pipedrive: fyll organisasjoner og personer

1. Egendefinerte felt på Organisasjon: Orgnr, Bransje, Ansatte, Omsetning, Daglig leder, DL e-post, DL grad, Fakturasignaler.
2. Eksporter organisasjoner (ID, navn, nettside, orgnr). `firmasett sjekk org.csv --ut org-sjekket.csv` → `firmasett berik-fil org-sjekket.csv --kolonne fs_orgnr --ut org-beriket.csv`.
3. Importer med ID som nøkkel. Pipedrive matcher på ID når kolonnen heter «ID».
4. Personer: eksporter med ID, navn, e-post, telefon, organisasjonens nettside som `domene`. `firmasett sjekk personer.csv`. Importer `fs_epost_status` og `fs_beste_epost`; filtrer på «avviker» og «du_mangler».
5. Automasjon: «Organisasjon opprettet» → webhook til n8n/Make → `GET /v1/selskaper/{orgnr}` eller `POST /v1/berik/person` med domene → oppdater felt.
