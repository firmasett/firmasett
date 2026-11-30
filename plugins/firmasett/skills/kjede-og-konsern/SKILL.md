---
name: firmasett-kjede-og-konsern
tittel: Kartlegg kjeder og konsern
description: Finn hvem som er del av en kjede eller et konsern, hvem som er morselskap, og hvor beslutningen egentlig tas før du ringer en avdeling.
kategori: konto
vanskelighet: middels
koblinger: [Claude, Claude Code]
utfall: finne nye prospekter
forfatter: Firmasett
eksempler:
  - Er Elkjøp Stormarked Horten en egen beslutningstaker eller styres det sentralt?
  - List alle barnehagene i Trondheim som er del av en kjede
relaterte: [moteforberedelse, sok-prospekter]
---
# Kartlegg kjeder og konsern

- `kjede=ja` i søk gir selskaper vi har merket som kjede (navneliste eller 3+ avdelinger). `konsern=ja` gir selskaper i konsern (fra registeret).
- I berikelsen: `selskap.kjede`, `kjedesignal` (hvorfor vi tror det), `konsern`, `morselskap`, `avdelinger` (antall underenheter), `holding`.
- Framgangsmåte for «hvor tas beslutningen»: berik selskapet → se `morselskap` → berik morselskapet (holding er tillatt på orgnr) → daglig leder der. Si hvem som sitter hvor.
- For lister: filtrer bort kjede når brukeren selger noe som kjøpes sentralt, eller behold dem og gå på morselskapet.

Beslutningstaker i en kjedeavdeling er sjelden avdelingens daglige leder for innkjøp av systemer; si det.
