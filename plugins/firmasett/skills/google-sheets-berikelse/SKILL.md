---
name: firmasett-google-sheets
tittel: Google Sheets: berik et ark
description: Last ned arket som CSV, kjør CLI-et, last opp igjen, eller bruk et ti-linjers Apps Script per rad. Hold mobil utenfor arket.
kategori: integrasjon
vanskelighet: enkel
koblinger: [Google Sheets, Excel, Claude Code, CSV]
utfall: vaske og fylle CRM
forfatter: Firmasett
eksempler:
  - Berik arket mitt med orgnr med bransje, omsetning og daglig leder
relaterte: [berik-liste-orgnr, sjekk-crm-mot-firmasett]
---
# Google Sheets: berik et ark

## CSV-veien (anbefalt)
1. Fil → Last ned → CSV.
2. `firmasett berik-fil ark.csv --kolonne orgnr --ut ark-beriket.csv` (eller `sjekk` hvis arket har kontaktpersoner).
3. Fil → Importer → erstatt gjeldende ark. `fs_`-kolonnene ligger til høyre.

## Apps Script-veien
```javascript
function FIRMASETT(orgnr, felt) {
  var r = UrlFetchApp.fetch("https://firmasett.no/v1/selskaper/" + orgnr, {headers: {Authorization: "Bearer " + PropertiesService.getScriptProperties().getProperty("FS")}, muteHttpExceptions: true});
  var d = JSON.parse(r.getContentText());
  if (d.status !== "ok") return d.status;
  var deler = felt.split("."); var v = d.resultat; deler.forEach(function(k){ v = v ? v[k] : ""; }); return v;
}
```
`=FIRMASETT(A2; "regnskap.omsetning")`, `=FIRMASETT(A2; "daglig_leder.epost")`. Hver celle er én berikelse; lim inn som verdier etterpå så arket ikke kaller på nytt.

## Mobil
Hent mobil separat og bevisst (`finn_mobil`, poeng). Ikke legg numre i delte ark uten grunn.
