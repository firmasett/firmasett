# Publisering (gjøres av et menneske, én gang per versjon)

Denne mappa er generert av `lag_offentlig.py`. Ikke rediger her; endre kilden og generer på nytt.

1. **GitHub** (offentlig repo `firmasett/firmasett`): commit endringene og push til `main`.
2. **PyPI**: push et versjonsmerke (`git tag v1.3.0 && git push origin v1.3.0`); `.github/workflows/publish.yml` bygger og laster opp uten token (trusted publishing).
3. **MCP-registeret**: `mcp-publisher login http --domain firmasett.no …` (eller bytt navn til `io.github.<bruker>/firmasett` og bruk `mcp-publisher login github`), så `mcp-publisher publish`.
   Navnet `no.firmasett/firmasett` må stå i README-en på PyPI (linja `mcp-name:` øverst) for at pakka skal godkjennes.
4. **Claude Code**: ingen innsending; `claude plugin marketplace add firmasett/firmasett` virker når repoet er offentlig. Sjekk først: `claude plugin validate ./plugins/firmasett && claude plugin validate ./`
5. **Kataloger**: Glama (innlogging, så `glama.json` i rota), Cursor Directory (innlogging), mcp.directory og mcpservers.org (skjema), Docker MCP Catalog (PR). PulseMCP og GitHubs register henter fra MCP-registeret.
6. **Connector-katalogene til Claude og ChatGPT**: søknadsskjema hos Anthropic og OpenAI; krever at OAuth virker (test med Claude.ai først).
