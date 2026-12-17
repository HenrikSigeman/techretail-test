"""TechRetails MCP-server med testverktyg (lektion 8).

MCP (Model Context Protocol) kopplar en AI-klient till verktyg. Den här servern
erbjuder två verktyg. En AI-assistent kan anropa dem, och du kan testa dem med pytest.

Kursen använder den officiella Python-SDK:n `mcp` version 2, där servern heter MCPServer.
Den gamla importen `from mcp.server.fastmcp import FastMCP` fungerar inte i version 2 –
många AI-assistenter föreslår den ändå. Det är ett bra exempel att granska med GRANSKA.

Kör:
    make mcp                                  lista verktygen
    uv run python -m mcp_server.server        starta servern (stdio), används av AI-klienten

TODO (lektion 8): Lägg till ett tredje verktyg, fraktkostnad(ordervarde: float) -> float,
som använder shipping_cost i src/techretail/pricing.py. Skriv en tydlig beskrivning
(docstring) – det är den AI-klienten läser för att förstå verktyget.
Skriv sedan ett test i tests/unit/test_mcp_server.py.
"""

from __future__ import annotations

import asyncio
import os
import sys
from pathlib import Path

import httpx
from mcp.server import MCPServer

# Prislogiken ligger i src/. pytest hittar den själv, men servern startas också direkt.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from techretail.pricing import apply_discount, shipping_cost  # noqa: E402

mcp = MCPServer(
    "techretail-testverktyg",
    instructions="Verktyg för att testa TechRetail AB:s övningsbutik. Används bara mot den lokala butiken.",
)


@mcp.tool()
def rabattpris(pris: float, procent: float) -> float:
    """Räkna ut priset efter en procentrabatt enligt TechRetails prisregler.

    pris: pris i kronor. procent: rabatt mellan 0 och 100. Resultatet avrundas till hela ören.
    """
    return apply_discount(pris, procent)


@mcp.tool()
def sok_produkter(sokord: str, max_antal: int = 5) -> list[dict]:
    """Sök produkter i den lokala övningsbutiken. Returnerar id, namn och pris i kronor."""
    base_url = os.environ.get("TECHRETAIL_URL", "http://127.0.0.1:8000")
    response = httpx.get(f"{base_url}/api/products", params={"q": sokord, "limit": max_antal}, timeout=10)
    response.raise_for_status()
    return [{"id": p["id"], "namn": p["name"], "pris_kr": p["price"]} for p in response.json()["items"]]


@mcp.tool()
def fraktkostnad(ordervarde : float) -> float:
    """Räkna ut frakten i kronor för ett ordervärde efter rabatt.
    
    Frakten är 49 kr under 500 kr och 0 kr från och med 500 kr.
    Ett negativt ordervärde ger ett fel.
    """
    return shipping_cost(ordervarde)

async def _list_tools() -> None:
    for tool in await mcp.list_tools():
        print(f"{tool.name}: {(tool.description or '').strip().splitlines()[0]}")


if __name__ == "__main__":
    if "--lista" in sys.argv:
        asyncio.run(_list_tools())
    else:
        mcp.run()
