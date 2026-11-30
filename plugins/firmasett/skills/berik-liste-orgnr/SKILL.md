---
name: firmasett-berik-liste-orgnr
tittel: Berik en liste med orgnr
description: CSV med organisasjonsnumre inn, CSV med regnskap, bransje, daglig leder med e-post og grad, fakturasignaler ut. Bruk CLI-et, tørrkjør først, gjenoppta ved stopp.
kategori: berikelse
vanskelighet: middels
koblinger: [Claude Code, CSV, Excel, Google Sheets]
utfall: få bekreftet e-post og mobil
forfatter: Firmasett
eksempler:
  - Berik denne fila med orgnr med regnskap og daglig leder
  - Legg på e-post til daglig leder for alle selskapene i arket
relaterte: [sjekk-crm-mot-firmasett, bygg-maalliste]
---
# Berik en liste med orgnr

Bruk CLI-et, ikke MCP, når det er en fil: radene holdes utenfor samtalen, framdrift lagres, og kvoten håndteres.

```bash
firmasett berik-fil liste.csv --kolonne orgnr --torrkjoring   # finner kolonnen, teller rader, viser kvote
firmasett berik-fil liste.csv --kolonne orgnr --grense 10      # prøv ti
firmasett berik-fil liste.csv --kolonne orgnr --ut beriket.csv # alt
```

- Orgnr-kolonnen finnes automatisk på `orgnr`, `organisasjonsnummer`, `org.nr`; `--kolonne` overstyrer. Mellomrom i numre fjernes.
- Utfila har alle originale kolonner + `fs_status`, `fs_navn`, `fs_bransje`, `fs_ansatte`, `fs_fylke`, `fs_kommune`, `fs_omsetning`, `fs_driftsresultat`, `fs_kundetype`, `fs_utestaende_anslag`, `fs_daglig_leder`, `fs_dl_epost`, `fs_dl_epost_grad`, `fs_dl_har_mobil`, `fs_dl_linkedin`, `fs_hjemmeside`, `fs_fakturasignaler`.
- `fs_status = ikke_funnet` betyr at orgnr ikke er i datasettet (ikke norsk, uten ansatte, eller feil nummer). Koster ingenting.
- Stopper jobben (kvote, nett): kjør samme kommando igjen; den fortsetter. `--omstart` begynner på nytt.
- Kvote: 1 berikelse per funnet rad. `firmasett konto` før store filer.

Etterpå: oppsummer for brukeren hvor mange som ble funnet, hvor mange som har e-post av grad A–C, og hvor mange som har mobil (hentes separat, poeng).
