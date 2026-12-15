"""Test av verktyget sok_produkter i kursens MCP-server (lektion 8).

Verktyget söker i övningsbutiken, så testet behöver butiken. Därför ligger det bland
API-testerna och inte bland komponenttesterna i tests/unit. I pipelinen körs API-testerna
efter steget som startar butiken. Ingen AI behövs: testet anropar verktyget direkt.
"""

import asyncio
from concurrent.futures import ThreadPoolExecutor

from mcp import Client

from mcp_server.server import mcp


def anropa(verktyg: str, argument: dict):
    """Anropa ett verktyg via MCP-protokollet och returnera svaret (samma som i tests/unit/test_mcp_server.py)."""

    async def _run():
        async with Client(mcp) as client:
            return await client.call_tool(verktyg, argument)

    with ThreadPoolExecutor(max_workers=1) as pool:
        return pool.submit(asyncio.run, _run()).result()


def test_exempel_sok_produkter_via_mcp(shop):
    svar = anropa("sok_produkter", {"sokord": "lampa", "max_antal": 3})
    assert not svar.is_error
    namn = [p["namn"] for p in svar.structured_content["result"]]
    assert "LED-lampa E27 806 lm" in namn
