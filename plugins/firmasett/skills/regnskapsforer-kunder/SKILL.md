---
name: firmasett-regnskapsforer-kunder
tittel: Finn kundene til et regnskapsbyrå eller en revisor
description: Alle selskaper som har et gitt byrå som regnskapsfører eller revisor. For byråer som vil kjenne porteføljen, og for leverandører som selger gjennom byråer.
kategori: prospektering
vanskelighet: middels
koblinger: [Claude, Claude Code, CSV]
utfall: finne nye prospekter
forfatter: Firmasett
eksempler:
  - Hvilke selskaper bruker Azets som regnskapsfører i Stavanger?
  - List kundene til BDO i Trøndelag med over 20 ansatte
relaterte: [sok-prospekter, bygg-maalliste]
---
# Finn kundene til et regnskapsbyrå eller en revisor

`sok_selskaper(regnskapsforer="azets", fylke="Rogaland")` eller `revisor="bdo"`. Delstreng, ikke eksakt; «Azets Insight AS» treffer på «azets». Tell først med `antall_kun=ja`.

Vanlige bruk:
- Byrået selv: porteføljeoversikt med regnskap og daglig leder (berik), for rådgivning og mersalg.
- Leverandør til byråer: finn byråer med mange kunder i en bransje (søk kunder, grupper på `roller.regnskapsforer` etter berikelse).
- Konkurrent: hvilke selskaper har byttet? (sammenlign to kjøringer over tid).

Regnskapsfører mangler for selskaper som fører selv; det er også et signal (de er kandidater for et byrå).
