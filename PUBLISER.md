# Publisering (gjøres av et menneske, én gang per versjon)

Denne mappa er generert av `lag_offentlig.py`. Ikke rediger her; endre kilden og generer på nytt.

1. **GitHub** (offentlig repo `firmasett/firmasett`): `git init && git add -A && git commit -m "Firmasett 1.3.0" && gh repo create firmasett/firmasett --public --source . --push`
2. **PyPI**: `python -m build && twine upload dist/*` (navnet `firmasett` var ledig 2026-11-20)
3. **MCP-registeret**: `mcp-publisher login http --domain firmasett.no …` (eller bytt navn til `io.github.<bruker>/firmasett` og bruk `mcp-publisher login github`), så `mcp-publisher publish`.
   Navnet `no.firmasett/firmasett` må stå i README-en på PyPI (linja `mcp-name:` øverst) for at pakka skal godkjennes.
4. **Claude Code**: ingen innsending; `claude plugin marketplace add firmasett/firmasett` virker når repoet er offentlig. Sjekk først: `claude plugin validate ./plugins/firmasett && claude plugin validate ./`
5. **Kataloger som henter selv eller tar imot innsending**: Smithery, Glama, PulseMCP, mcp.so, Cursor Directory, Docker MCP Catalog. De fleste trenger bare repo-adressen eller `https://firmasett.no/mcp`.
6. **Connector-katalogene til Claude og ChatGPT**: søknadsskjema hos Anthropic og OpenAI; krever at OAuth virker (test med Claude.ai først).
