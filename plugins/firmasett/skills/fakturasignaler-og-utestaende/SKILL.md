---
name: firmasett-fakturasignaler
tittel: Finn selskaper etter fakturasignaler og utestående
description: For inkasso, purring, factoring, regnskap og betalingsløsninger: selskaper som fakturerer mange, purrer selv, bruker avtalegiro, eller har mye utestående. Med forbehold om at anslag er anslag.
kategori: research
vanskelighet: avansert
koblinger: [Claude, Claude Code, CSV]
utfall: finne nye prospekter
forfatter: Firmasett
eksempler:
  - B2C-selskaper på faktura i Vestland med over én million utestående og purregebyr på nettsida
  - Hvilke barnehager i Oslo nevner inkasso?
  - Selskaper med høy fordringsandel i bygg i Rogaland
relaterte: [sok-prospekter, bygg-maalliste]
---
# Finn selskaper etter fakturasignaler og utestående

## Filtrene

- `signal=purregebyr|inkasso|forsinkelsesrente|avtalegiro|efaktura|ehf|abonnement|nettbutikk`: ordet står på nettsida.
- `fakturerer_mange=ja`: nettsida nevner purring eller inkasso.
- `kundetype=B2C|B2B|begge`, `utestaende_min`, `kunder_min`, `fakturaer_min`: anslag per bransje og regnskap.
- Sortering: `sorter=utestaende` eller `fakturaer`.
- I berikelsen: `regnskap.fordringer` og `fordringer_andel` (faktiske tall), `signaler.inkassoselskap`, `signaler.betalingsmaate_nettside`.

## Framgangsmåte

1. Tell med `antall_kun=ja`. Signalfiltrene er strenge (de krever at ordet står på sida); start med `fakturerer_mange=ja` og stram inn.
2. Hent og berik toppen. Vis `fordringer` fra regnskapet ved siden av anslaget, så brukeren ser hva som er målt og hva som er regnet.
3. Si tydelig: «Utestående-anslag er 85 % av kundefordringene i siste regnskap, eller omsetning × bransjens kredittdager når regnskap mangler.»

## Hvem passer hva

| Brukerens produkt | Filtre |
|---|---|
| Purretjeneste / inkasso | `kundetype=B2C`, `signal=purregebyr`, `utestaende_min` |
| Factoring | `kundetype=B2B`, `omsetning_min`, høy `fordringer_andel` i berikelsen |
| Avtalegiro / betaling | `signal=abonnement`, `fakturaer_min` |
| Regnskapsbyrå | `ansatte_min=3`, uten `regnskapsforer` (gjør det ikke selv ennå), nyeste |
