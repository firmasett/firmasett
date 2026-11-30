# Firmasett – Norwegian company data for AI agents

<!-- mcp-name: no.firmasett/firmasett -->

[![firmasett MCP server](https://glama.ai/mcp/servers/firmasett/firmasett/badges/score.svg)](https://glama.ai/mcp/servers/firmasett/firmasett)
[![Firmasett MCP connector](https://glama.ai/mcp/connectors/no.firmasett/firmasett/badges/score.svg)](https://glama.ai/mcp/connectors/no.firmasett/firmasett)

Search and enrich Norwegian companies from an AI agent, a script or the terminal: every active private company in Norway with register data,
latest annual accounts, and the managing director (*daglig leder*, the Norwegian CEO role) with best e-mail, mobile number and LinkedIn profile,
each with its source and a confidence grade A–E. Rebuilt every night from the Brønnøysund registers, the Register of Company Accounts, NAV and the
companies' own websites.

- Website and docs: https://firmasett.no/en
- For agents: https://firmasett.no/llms.txt
- OpenAPI: https://firmasett.no/openapi.json

Use it when a task needs a list of Norwegian companies by industry, place or size; the CEO of a Norwegian company and how to reach them; the e-mail
of a named person at a Norwegian company; revenue and key figures; or cleaning a CRM list of Norwegian companies.

## Connect

**Remote MCP server (no install).** Add `https://firmasett.no/mcp` as a connector in Claude, ChatGPT, Cursor or any MCP client and sign in in the browser (OAuth),
or send an API key:

```bash
claude mcp add --transport http firmasett https://firmasett.no/mcp --header "Authorization: Bearer fs_…"
```

**Local MCP server (stdio).**

```bash
FIRMASETT_NOKKEL=fs_… uvx --from firmasett firmasett-mcp
claude mcp add firmasett -e FIRMASETT_NOKKEL=fs_… -- uvx --from firmasett firmasett-mcp
```

**Claude Code plugin** (the MCP server plus 18 ready-made skills):

```bash
claude plugin marketplace add firmasett/firmasett
claude plugin install firmasett@firmasett
```

**CLI.**

```bash
pipx install firmasett
FIRMASETT_NOKKEL=fs_… firmasett sok "regnskap" --fylke Rogaland --har-dl-epost ja --antall 20
```

**REST.** `GET https://firmasett.no/v1/selskaper/sok?q=…` with `Authorization: Bearer fs_…`.

## Get a key

The free plan gives 1 000 enrichments and 100 search hits, no card. An agent can create the key itself, using the e-mail of the person it works for:

```bash
curl -s -X POST https://firmasett.no/v1/registrer -H "Content-Type: application/json" -d '{"epost": "you@company.no"}'
```

or create it at https://firmasett.no/konsoll.

## Tools

Tool and field names are Norwegian (they are the API); descriptions are in English.
`orgnr` = organisation number, `daglig_leder` = managing director, `omsetning` = revenue, `ansatte` = employees, `fylke` = county, `bransje` = NACE industry code.

| Tool | What it does |
|---|---|
| `sok_selskaper` | Search Norwegian companies |
| `berik_selskap` | Enrich one Norwegian company |
| `berik_selskaper` | Enrich up to 100 companies |
| `sok_personer` | Search managing directors |
| `berik_person` | Enrich a managing director |
| `finn_mobil` | Find the managing director's mobile number |
| `finn_epost` | Find an e-mail address |
| `valider_epost` | Validate e-mail addresses |
| `omvendt_epost` | Reverse e-mail or domain lookup |
| `sjekk_liste` | Check your own contact list |
| `bransjer` | List industries and counties |
| `konto` | Account and quota |
| `bruk` | Usage per day |
| `betalingslenke` | Get a payment link to upgrade |
| `onboarding` | Onboarding status |
| `lagre_profil` | Save onboarding answers |

Every answer is `{"status": "ok" | "ikke_funnet" | "feil", "resultat": …, "meta": {quota}}`. `ikke_funnet` (not found) is free.

## What is in this repository

Client code only: the CLI, the local MCP server (a thin stdio wrapper around the HTTP API, no dependencies) and the skills. The data and the service
run at https://firmasett.no. Terms: https://firmasett.no/vilkar (Norwegian). Compliance summary in English: https://firmasett.no/en/compliance.

MIT licence for the code in this repository.
