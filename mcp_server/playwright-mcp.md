# Playwright MCP mot övningsbutiken (lektion 8)

Playwright MCP låter en AI-assistent styra en webbläsare: öppna sidor, klicka och läsa innehåll. I lektion 2 såg du en demo. Nu provar du själv i Codespaces med en gratis AI-klient.

## Steg

1. Kontrollera att butiken är igång: `make shop-status`.
   **Förväntat resultat:** `Butiken svarar på http://127.0.0.1:8000`.
2. Öppna filen `.vscode/mcp.json`. Den kopplar in två MCP-servrar: Playwright MCP (version låst) och kursens egen server `techretail-testverktyg`.
3. Klicka på **Start** ovanför respektive server i filen.
4. Öppna chatten i VS Code (Copilot Free) och välj läget **Agent**.
5. Be assistenten: *"Öppna http://127.0.0.1:8000, sök efter lampa och berätta vilka produkter som finns och vad de kostar. Ändra ingenting."*
6. Godkänn varje verktygsanrop först när du har läst vad det gör.

## Granska och logga

Skriv en post i `ai/AI-logg.md` med GRANSKA-kortet. Fundera särskilt på:

- **Bryt:** stämmer svaret med butiken? Kontrollera med `make test-api` eller i webbläsaren.
- **Data:** vad skickades till AI-tjänsten? Sidinnehåll från en webbsida är indata som kan innehålla instruktioner (promptinjektion).
- **Kostnad:** hur många verktygsanrop gjorde agenten?

> *Om det blir fel:* står det att `npx` saknas? Kör `node --version` – Codespaces har Node 22. Lokalt behöver du Node 22 eller senare.
