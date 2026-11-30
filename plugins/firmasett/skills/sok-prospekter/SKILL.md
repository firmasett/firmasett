---
name: firmasett-sok-prospekter
tittel: Søk B2B-prospekter i Norge
description: Finn norske selskaper og daglige ledere med filtre på bransje, sted, størrelse, kundetype, utestående-anslag og fakturasignaler. Tell gratis først, hent så, vis grad på kontaktinfo.
kategori: prospektering
vanskelighet: enkel
koblinger: [Claude, ChatGPT, Claude Code, CSV]
utfall: finne nye prospekter
forfatter: Firmasett
eksempler:
  - Finn 25 tannlegekontorer i Trøndelag med over 5 ansatte der daglig leder har e-post
  - Hvilke regnskapsbyråer i Bergen nevner purregebyr på nettsida?
  - B2C-selskaper på faktura i Vestland med anslått utestående over én million
relaterte: [bygg-maalliste, finn-kontakt, fakturasignaler-og-utestaende]
---
# Søk B2B-prospekter i Norge

Bruk når brukeren vil finne selskaper eller daglige ledere i Norge etter kriterier. Forutsetter at Firmasett er koblet til (MCP-verktøyene `sok_selskaper`, `sok_personer`, `berik_selskap`), eller CLI-et `firmasett`.

## Framgangsmåte

1. **Oversett kriteriene til filtre.** Bransje → NACE-prefiks (`bransjer` gir lista; vanlige: 69.2 regnskap, 86.23 tannlege, 41 bygg, 56.1 restaurant, 85.1 barnehage, 47 detaljhandel, 62 IT). Sted → `fylke` (flere med komma) eller `kommune`. Størrelse → `ansatte_min/maks`, `omsetning_min/maks`. Kundetype → `B2B|B2C|begge|offentlig`. Fakturering → `signal` (purregebyr, inkasso, avtalegiro, efaktura, ehf, abonnement) eller `fakturerer_mange=ja`. Kontakt → `har_dl_epost=ja`, `har_dl_mobil=ja`.
2. **Tell først.** Kall `sok_selskaper` med `antall_kun=ja`. Gratis. Er totalen over det brukeren trenger, stram inn (mindre område, flere ansatte, sortering). Under 10: løsne det minst viktige filteret.
3. **Hent.** `antall` inntil 100 per side, `side` for neste. Hvert treff teller som søketreff; `meta.sok.igjen` sier hva som er igjen. Ikke hent flere sider enn brukeren ba om.
4. **Vis.** Tabell med Firma, Orgnr, Kommune, Ansatte, Omsetning, Daglig leder, E-post (ja/nei), Mobil (ja/nei). Si totalen og hvor mange som vises.
5. **Tilby neste steg.** Berike de valgte (`berik_selskap`, 1 berikelse hver) gir e-post med grad og regnskap. Mobil (`finn_mobil`) koster telefonpoeng: spør før du henter mer enn 3.

## Regler

- Vis alltid `grad` (A–E) ved kontaktverdier. A/B kan brukes direkte, C med forbehold, D/E må valideres.
- Rapporter `meta.sok.igjen` når den nærmer seg null. Ved 429: vent `Retry-After` sekunder.
- Ikke SMS uten samtykke; si det hvis brukeren foreslår SMS.
- Holding og inkasso er filtrert bort i søk; det er ment.

## Utdata

Tabell i samtalen, eller CSV via CLI: `firmasett sok --bransje 86.23 --fylke "Trøndelag" --ansatte-min 5 --har-dl-epost ja --alle --ut tannleger.csv`.
