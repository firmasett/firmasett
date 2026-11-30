#!/usr/bin/env python3
"""Firmasett CLI. Nøkkel i FIRMASETT_NOKKEL, tjeneste i FIRMASETT_URL (standard https://firmasett.no).

    firmasett konto                      plan, kvoter og forbruk (gratis)
    firmasett bruk                       forbruk per dag (gratis)
    firmasett sok "regnskap" --fylke Rogaland --har-dl-epost ja --antall 20 [--csv] [--json] [--alle --ut fil.csv]
    firmasett sok --bransje 69.2 --antall-kun ja          bare tell (gratis)
    firmasett berik 810034882 [flere orgnr …]
    firmasett personer "Nordmann" --fylke Oslo
    firmasett person --orgnr 810034882 | --navn "Kari Nordmann" --firma "Jæren Regnskap" | --domene firma.no
    firmasett mobil --orgnr 810034882
    firmasett epost finn --fornavn Kari --etternavn Nordmann --domene firma.no
    firmasett epost valider kari@firma.no [flere …]
    firmasett epost omvendt kari@firma.no
    firmasett sjekk kunder.csv --ut sjekket.csv [--torrkjoring] [--grense 10]     egne kontakter mot Firmasett
    firmasett berik-fil liste.csv --kolonne orgnr --ut beriket.csv [--torrkjoring] [--grense 10] [--omstart]
    firmasett bransjer
    firmasett skill install [navn …] [--dir ~/.claude/skills]     ferdigheter fra biblioteket
Filtre til sok/personer: --bransje --fylke --kommune --kundetype --ansatte-min/-maks --omsetning-min/-maks --stiftet-min/-maks
--utestaende-min/-maks --kunder-min --fakturaer-min --kan-sms --har-dl-mobil --har-dl-epost --har-dl-linkedin --har-nettside
--har-regnskap --fakturerer-mange --kjede --konsern --signal --regnskapsforer --revisor --regnskapssystem --sorter --antall --side --antall-kun
JSON når utdata ikke er en terminal. Avslutningskoder: 0 ok, 1 feil bruk, 2 feil fra tjenesten, 3 kvote brukt opp.
"""
import argparse
import csv
import json
import os
import sys
import time
import urllib.request

from firmasett import mcp_server as api  # noqa: E402 — samme HTTP-klient

FILTRE = ["bransje", "fylke", "kommune", "kundetype", "ansatte_min", "ansatte_maks", "omsetning_min", "omsetning_maks", "stiftet_min", "stiftet_maks", "utestaende_min",
          "utestaende_maks", "kunder_min", "fakturaer_min", "kan_sms", "har_dl_mobil", "har_dl_epost", "har_dl_linkedin", "har_nettside", "har_regnskap", "fakturerer_mange",
          "kjede", "konsern", "signal", "regnskapsforer", "revisor", "regnskapssystem", "status", "register", "sorter", "antall", "side", "antall_kun"]
KOLONNER = {"orgnr": ["orgnr", "organisasjonsnummer", "org.nr", "org_nr", "orgnummer"], "firma": ["firma", "selskap", "bedrift", "company", "navn_firma", "firmanavn"],
            "domene": ["domene", "domain", "nettside", "website", "hjemmeside", "url"], "navn": ["navn", "name", "kontakt", "kontaktperson", "person"],
            "epost": ["epost", "e-post", "email", "e-mail", "mail"], "telefon": ["telefon", "mobil", "phone", "tlf", "mobile"], "linkedin": ["linkedin"], "tittel": ["tittel", "title", "stilling"]}


def feil(melding, kode=1):
    print(melding, file=sys.stderr)
    sys.exit(kode)


def skriv(d, som_json=False, som_csv=False):
    r = d.get("resultat") if isinstance(d, dict) else None
    treff = (r or {}).get("treff") if isinstance(r, dict) else None
    if som_csv and treff:
        w = csv.DictWriter(sys.stdout, fieldnames=list(treff[0].keys()))
        w.writeheader(); w.writerows(treff)
        return
    if som_json or not treff or not sys.stdout.isatty():
        print(json.dumps(d, ensure_ascii=False, indent=1))
        return
    onsket = ["orgnr", "navn", "firma", "daglig_leder", "tittel", "ansatte", "fylke", "har_dl_epost", "har_epost", "har_dl_mobil", "har_mobil", "kan_sms", "kundetype", "omsetning"]
    kol = [k for k in onsket if k in treff[0]][:9]
    bredde = {k: max(len(k), *(len(str(x.get(k, ""))) for x in treff)) for k in kol}
    print("  ".join(k.ljust(min(bredde[k], 32)) for k in kol))
    for x in treff:
        print("  ".join(str("ja" if x.get(k) is True else "nei" if x.get(k) is False else x.get(k, "") or "")[:32].ljust(min(bredde[k], 32)) for k in kol))
    m = d.get("meta") or {}
    print(f"{r['antall']} av {r['total']} (side {r['side']}) · søketreff igjen {m.get('sok', {}).get('igjen', '?')}", file=sys.stderr)


def vent_eller_feil(d):
    """429: vent til Retry-After hvis --vent, ellers avslutt med kode 3."""
    if isinstance(d, dict) and d.get("status") == "feil":
        kode = d["feil"].get("kode")
        if kode == "kvote_brukt":
            return "kvote"
        feil(f"{kode}: {d['feil'].get('melding')}", 2)
    return None


def kolonnekart(felt, overstyr):
    kart = {}
    lav = {f.lower().strip(): f for f in felt}
    for maal, kandidater in KOLONNER.items():
        if overstyr.get(maal):
            kart[maal] = overstyr[maal]
            continue
        for k in kandidater:
            if k in lav:
                kart[maal] = lav[k]
                break
    return kart


def les_csv(sti):
    with open(sti, newline="", encoding="utf-8-sig") as f:
        prove = f.read(4096); f.seek(0)
        try:
            dialekt = csv.Sniffer().sniff(prove, delimiters=",;\t")
        except csv.Error:
            dialekt = csv.excel
        rader = list(csv.DictReader(f, dialect=dialekt))
    return rader, dialekt


def fil_jobb(a, slag):
    """sjekk og berik-fil: les CSV, kjør i bunker på 100, skriv ut-CSV med alle originale kolonner + nye, gjenoppta ved stopp."""
    if not a.resten:
        feil("Oppgi CSV-fila.")
    inn = a.resten[0]
    rader, dialekt = les_csv(inn)
    if not rader:
        feil("Tom fil.")
    ut_sti = a.ut or inn.rsplit(".", 1)[0] + ("-sjekket.csv" if slag == "sjekk" else "-beriket.csv")
    kart = kolonnekart(rader[0].keys(), {"orgnr": a.kolonne} if a.kolonne else {})
    if slag == "sjekk" and not any(k in kart for k in ("orgnr", "firma", "domene", "epost")):
        feil(f"Fant ingen kolonne for orgnr, firma, domene eller e-post. Kolonner: {', '.join(rader[0].keys())}")
    if slag == "berik" and "orgnr" not in kart:
        feil(f"Fant ingen orgnr-kolonne. Bruk --kolonne. Kolonner: {', '.join(rader[0].keys())}")
    gjort = {}
    if os.path.exists(ut_sti) and not a.omstart:
        with open(ut_sti, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                gjort[r.get("_rad")] = r
    konto_ = api.kall("GET", "/v1/konto")
    if konto_.get("status") != "ok":
        feil("Nøkkelen virker ikke: " + json.dumps(konto_, ensure_ascii=False), 2)
    m = konto_["meta"]
    igjen = m["berikelser"]["igjen"]
    aa_gjore = [(i, r) for i, r in enumerate(rader) if str(i) not in gjort]
    if a.grense:
        aa_gjore = aa_gjore[:a.grense]
    print(f"{len(rader)} rader i {inn}, {len(gjort)} alt gjort, {len(aa_gjore)} å gjøre. Kolonner: {kart}. Berikelser igjen i vinduet: {igjen} ({m['plan']}).", file=sys.stderr)
    if a.torrkjoring:
        print("Tørrkjøring: ingen kall gjort.", file=sys.stderr)
        return
    nye_felt = (["_rad", "fs_treff", "fs_orgnr", "fs_firma", "fs_daglig_leder", "fs_epost_status", "fs_beste_epost", "fs_beste_epost_grad", "fs_telefon_status", "fs_har_mobil", "fs_melding"] if slag == "sjekk"
                else ["_rad", "fs_status", "fs_navn", "fs_bransje", "fs_ansatte", "fs_fylke", "fs_kommune", "fs_omsetning", "fs_driftsresultat", "fs_kundetype", "fs_utestaende_anslag",
                      "fs_daglig_leder", "fs_dl_epost", "fs_dl_epost_grad", "fs_dl_har_mobil", "fs_dl_linkedin", "fs_hjemmeside", "fs_fakturasignaler"])
    felt = list(rader[0].keys()) + [f for f in nye_felt if f not in rader[0]]
    skriv_hode = not (os.path.exists(ut_sti) and gjort)
    with open(ut_sti, "a" if gjort else "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=felt, extrasaction="ignore")
        if skriv_hode:
            w.writeheader()
        for start in range(0, len(aa_gjore), 100):
            bunke = aa_gjore[start:start + 100]
            if slag == "sjekk":
                kropp = {"rader": [{**{maal: r.get(kol, "") for maal, kol in kart.items()}, "id": str(i)} for i, r in bunke]}
                d = api.kall("POST", "/v1/sjekk", None, kropp)
            else:
                d = api.kall("POST", "/v1/selskaper/berik", None, {"orgnrs": [str(r.get(kart["orgnr"], "")).replace(" ", "") for _, r in bunke]})
            while vent_eller_feil(d) == "kvote":
                if a.ikke_vent:
                    print(f"Kvoten er brukt opp. {start} rader skrevet til {ut_sti}; kjør samme kommando igjen senere for å fortsette.", file=sys.stderr)
                    sys.exit(3)
                print("Kvoten er brukt opp i dette vinduet; venter 10 min …", file=sys.stderr)
                time.sleep(600)
                d = api.kall("POST", "/v1/sjekk" if slag == "sjekk" else "/v1/selskaper/berik", None, kropp if slag == "sjekk" else {"orgnrs": [str(r.get(kart["orgnr"], "")) for _, r in bunke]})
            res = d["resultat"]["resultater"]
            for (i, r), x in zip(bunke, res):
                rad = dict(r); rad["_rad"] = str(i)
                if slag == "sjekk":
                    rad.update({"fs_treff": x.get("treff"), "fs_orgnr": x.get("orgnr", ""), "fs_firma": x.get("firma", ""), "fs_daglig_leder": x.get("daglig_leder", ""),
                                "fs_epost_status": x.get("epost_status", ""), "fs_beste_epost": x.get("beste_epost", ""), "fs_beste_epost_grad": x.get("beste_epost_grad", ""),
                                "fs_telefon_status": x.get("telefon_status", ""), "fs_har_mobil": x.get("har_mobil", ""), "fs_melding": x.get("melding", "")})
                else:
                    s, dl = x.get("selskap", {}), x.get("daglig_leder", {})
                    rad.update({"fs_status": x.get("status"), "fs_navn": s.get("navn", ""), "fs_bransje": s.get("bransje", ""), "fs_ansatte": s.get("ansatte", ""), "fs_fylke": s.get("fylke", ""),
                                "fs_kommune": s.get("kommune", ""), "fs_omsetning": x.get("regnskap", {}).get("omsetning", ""), "fs_driftsresultat": x.get("regnskap", {}).get("driftsresultat", ""),
                                "fs_kundetype": x.get("anslag", {}).get("kundetype", ""), "fs_utestaende_anslag": x.get("anslag", {}).get("utestaende_anslag", ""),
                                "fs_daglig_leder": dl.get("navn", ""), "fs_dl_epost": dl.get("epost", ""), "fs_dl_epost_grad": dl.get("epost_grad", ""), "fs_dl_har_mobil": dl.get("har_mobil", ""),
                                "fs_dl_linkedin": dl.get("linkedin", ""), "fs_hjemmeside": s.get("hjemmeside", ""), "fs_fakturasignaler": x.get("signaler", {}).get("fakturasignaler", "")})
                w.writerow(rad)
            f.flush()
            m = d.get("meta") or {}
            print(f"  {min(start + 100, len(aa_gjore))}/{len(aa_gjore)}  berikelser igjen {m.get('berikelser', {}).get('igjen', '?')}", file=sys.stderr)
    print(f"Ferdig → {ut_sti}", file=sys.stderr)


def skill_install(a):
    katalog = os.path.expanduser(a.dir or "~/.claude/skills")
    navn = a.resten[1:] if len(a.resten) > 1 else []
    if not navn:
        req = urllib.request.Request(api.URL + "/bibliotek?format=md", headers={"User-Agent": "firmasett-cli"})
        with urllib.request.urlopen(req, timeout=30) as r:
            tekst = r.read().decode()
        navn = [l.split("](/bibliotek/")[1].split(")")[0] for l in tekst.splitlines() if "](/bibliotek/" in l]
    for n in navn:
        req = urllib.request.Request(f"{api.URL}/bibliotek/{n}/SKILL.md", headers={"User-Agent": "firmasett-cli"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                innhold = r.read().decode()
        except Exception as e:  # noqa: BLE001
            print(f"  {n}: {e}", file=sys.stderr)
            continue
        maal = os.path.join(katalog, f"firmasett-{n}")
        os.makedirs(maal, exist_ok=True)
        with open(os.path.join(maal, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write(innhold)
        print(f"  {maal}/SKILL.md", file=sys.stderr)
    print(f"{len(navn)} ferdigheter installert i {katalog}. Start Claude Code på nytt for å ta dem i bruk.", file=sys.stderr)


def main():
    p = argparse.ArgumentParser(prog="firmasett", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("kommando", nargs="?", default="konto")
    p.add_argument("resten", nargs="*")
    for f in FILTRE:
        p.add_argument("--" + f.replace("_", "-"))
    for f in ("orgnr", "navn", "firma", "domene", "fornavn", "etternavn", "ut", "kolonne", "dir", "api_key"):
        p.add_argument("--" + f.replace("_", "-"))
    p.add_argument("--grense", type=int)
    p.add_argument("--json", action="store_true"); p.add_argument("--csv", action="store_true"); p.add_argument("--alle", action="store_true")
    p.add_argument("--torrkjoring", "--dry-run", action="store_true"); p.add_argument("--omstart", action="store_true"); p.add_argument("--ikke-vent", action="store_true")
    a = p.parse_args()
    if a.api_key:
        api.NOKKEL = a.api_key
    if not api.NOKKEL:
        feil("Sett FIRMASETT_NOKKEL=fs_… (gratis nøkkel på https://firmasett.no/konsoll) eller bruk --api-key.")
    filt = {f: getattr(a, f) for f in FILTRE if getattr(a, f)}
    k, r = a.kommando, a.resten
    if k == "konto":
        d = api.kall("GET", "/v1/konto")
    elif k == "bruk":
        d = api.kall("GET", "/v1/bruk")
    elif k in ("sok", "personer"):
        sti = "/v1/selskaper/sok" if k == "sok" else "/v1/personer/sok"
        if a.alle:
            alle, side = [], 1
            while True:
                d = api.kall("GET", sti, {"q": " ".join(r), **filt, "antall": 100, "side": side})
                if vent_eller_feil(d) == "kvote":
                    print(f"Kvoten er brukt opp etter {len(alle)} treff.", file=sys.stderr); break
                alle += d["resultat"]["treff"]
                if len(alle) >= d["resultat"]["total"] or not d["resultat"]["treff"]:
                    break
                side += 1
            d["resultat"]["treff"], d["resultat"]["antall"] = alle, len(alle)
            if a.ut:
                with open(a.ut, "w", newline="", encoding="utf-8") as f:
                    w = csv.DictWriter(f, fieldnames=list(alle[0].keys()) if alle else ["orgnr"]); w.writeheader(); w.writerows(alle)
                print(f"{len(alle)} rader → {a.ut}", file=sys.stderr); return
        else:
            d = api.kall("GET", sti, {"q": " ".join(r), **filt})
    elif k == "berik":
        orgnrs = r or ([a.orgnr] if a.orgnr else [])
        d = api.kall("GET", f"/v1/selskaper/{orgnrs[0]}") if len(orgnrs) == 1 else api.kall("POST", "/v1/selskaper/berik", None, {"orgnrs": orgnrs})
    elif k == "person":
        d = api.kall("POST", "/v1/berik/person", None, {x: getattr(a, x) for x in ("orgnr", "navn", "firma", "domene") if getattr(a, x)})
    elif k == "mobil":
        d = api.kall("POST", "/v1/telefon/finn", None, {x: getattr(a, x) for x in ("orgnr", "firma", "domene") if getattr(a, x)})
    elif k == "epost" and r and r[0] == "finn":
        d = api.kall("POST", "/v1/epost/finn", None, {x: getattr(a, x) for x in ("fornavn", "etternavn", "navn", "domene", "orgnr", "firma") if getattr(a, x)})
    elif k == "epost" and r and r[0] == "valider":
        d = api.kall("POST", "/v1/epost/valider", None, {"eposter": r[1:]})
    elif k == "epost" and r and r[0] == "omvendt":
        d = api.kall("GET", "/v1/epost/omvendt", {"epost": r[1] if len(r) > 1 and "@" in r[1] else "", "domene": r[1] if len(r) > 1 and "@" not in r[1] else ""})
    elif k == "sjekk":
        fil_jobb(a, "sjekk"); return
    elif k == "berik-fil":
        fil_jobb(a, "berik"); return
    elif k == "bransjer":
        d = api.kall("GET", "/v1/bransjer")
    elif k == "skill" and r and r[0] == "install":
        skill_install(a); return
    else:
        p.print_help(); sys.exit(1)
    skriv(d, a.json, a.csv)
    if isinstance(d, dict) and d.get("status") == "feil":
        sys.exit(3 if d["feil"].get("kode") == "kvote_brukt" else 2)


if __name__ == "__main__":
    main()
