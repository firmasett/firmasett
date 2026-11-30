---
name: firmasett-innkommende-lead
tittel: Berik innkommende leads automatisk
description: Skjema med e-post eller orgnr → fullt selskapsbilde → ruting etter størrelse og bransje. Oppskrift for n8n, Make og egen kode.
kategori: berikelse
vanskelighet: middels
koblinger: [n8n, Make, Zapier, HubSpot]
utfall: kvalifisere innkommende leads
forfatter: Firmasett
eksempler:
  - Sett opp berikelse av leads fra kontaktskjemaet
relaterte: [omvendt-epost, hubspot-vask-og-utfyll]
---
# Berik innkommende leads automatisk

1. **Inn:** e-post fra skjema. Fridomene? Hopp over (privat).
2. **Oppslag:** `GET /v1/epost/omvendt?epost=…`. `ikke_funnet` → prøv `?domene=` → fortsatt ikke: marker «ukjent selskap».
3. **Ut:** `selskap.navn`, `orgnr`, `bransje`, `ansatte`, `regnskap.omsetning`, `anslag.kundetype`, `daglig_leder.navn` og `epost` med grad, `treff` (er innsenderen daglig leder?).
4. **Rut:** ansatte ≥ 50 eller omsetning ≥ 50 mill → senior; bransje i ICP → prioritert; innsender er daglig leder → ring i dag.
5. **Skriv tilbake** til CRM-et. 1 berikelse per lead.

n8n: HTTP Request (GET, hode `Authorization: Bearer fs_…`) → IF `$json.status == "ok"` → Set → CRM-node. Make: HTTP → Router. Hold nøkkelen i en credential, ikke i noden.
