---
name: firmasett-sjekk-crm
tittel: Sjekk CRM-et mot Firmasett
description: Vask en kundeliste eller et CRM: finn kontakter som ikke lenger er daglig leder, e-poster som avviker, numre som er gamle, og hull vi kan fylle. Rad for rad, med forslag.
kategori: datakvalitet
vanskelighet: middels
koblinger: [Claude, Claude Code, CSV, HubSpot, Pipedrive, Tripletex]
utfall: vaske og fylle CRM
forfatter: Firmasett
eksempler:
  - Her er kundelista fra Tripletex. Hvem har byttet daglig leder?
  - Sjekk disse 80 kontaktene og si hvilke e-poster som er feil
relaterte: [berik-liste-orgnr, hubspot-vask-og-utfyll, valider-epostliste]
---
# Sjekk CRM-et mot Firmasett

## Med fil (anbefalt)

```bash
firmasett sjekk kunder.csv --torrkjoring
firmasett sjekk kunder.csv --ut sjekket.csv
```

Kolonner gjenkjennes: orgnr, firma, domene/nettside, navn/kontaktperson, epost/email, telefon/mobil. Minst orgnr, domene, firma eller en jobb-e-post per rad.

## I samtale (inntil 100 rader)

`sjekk_liste(rader=[{id, orgnr, firma, domene, navn, epost, telefon}, …])`.

## Tolk svaret per rad

| Felt | Betyr | Gjør |
|---|---|---|
| `treff=ingen` | Selskapet finnes ikke hos oss | Sjekk orgnr; kan være uten ansatte eller utenlandsk |
| `treff=selskap` + `melding` | Kontaktpersonen er ikke daglig leder (lenger) | Foreslå ny kontakt: `daglig_leder` i svaret |
| `epost_status=lik` | Stemmer | Ingenting |
| `epost_status=avviker` | Vi har en annen adresse | Vis `beste_epost` + grad; anbefal bytte hvis grad A/B |
| `epost_status=vi_mangler` | Dere har noe vi ikke har | Ingenting (dere har bidratt) |
| `epost_status=du_mangler` | Vi har, dere mangler | Fyll inn `beste_epost` |
| `telefon_status=avviker` | Vi har et annet nummer | Tilby `finn_mobil` (poeng) |
| `telefon_status=du_mangler` + `har_mobil` | Vi har nummer | Tilby `finn_mobil` (poeng) |

## Rapport til brukeren

Tell per kategori: «38 av 40 funnet. 6 har byttet daglig leder. 4 e-poster avviker (3 av dem grad A hos oss). 9 mangler e-post som vi har. 12 mangler mobil som vi har (12 poeng).» Tilby CSV med forslag, og spør før mobil.

## Merk

Innsendte verdier lagres som bidrag (vilkår § 6). Si det kort hvis brukeren spør hva som skjer med dataene.
