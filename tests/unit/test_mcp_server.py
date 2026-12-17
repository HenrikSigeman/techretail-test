"""Tester för MCP-servern i mcp_server/server.py (lektion 8).

Testerna kopplar en MCP-klient direkt till servern i minnet (in-memory). Ingen AI behövs:
vi kontrollerar att verktygen finns, att de har beskrivningar och att de svarar rätt.
Testerna här klarar sig utan butiken. Testet av sok_produkter behöver butiken och ligger
därför bland API-testerna, i tests/api/test_mcp_sok_produkter.py.
"""

import asyncio
from concurrent.futures import ThreadPoolExecutor

from mcp import Client

from mcp_server.server import mcp


def kor(coroutine_function):
    """Kör asynkron kod i en egen tråd (Playwright-testerna har redan en händelseloop igång)."""
    with ThreadPoolExecutor(max_workers=1) as pool:
        return pool.submit(asyncio.run, coroutine_function()).result()


def anropa(verktyg: str, argument: dict):
    """Anropa ett verktyg via MCP-protokollet och returnera svaret."""

    async def _run():
        async with Client(mcp) as client:
            return await client.call_tool(verktyg, argument)

    return kor(_run)


def verktyg() -> dict:
    """Alla verktyg som servern erbjuder, som {namn: beskrivning}."""

    async def _run():
        async with Client(mcp) as client:
            return {t.name: t.description or "" for t in (await client.list_tools()).tools}

    return kor(_run)


def test_exempel_alla_verktyg_har_beskrivning():
    tools = verktyg()
    assert {"rabattpris", "sok_produkter"} <= set(tools)
    assert all(len(description) > 20 for description in tools.values())

def test_fraktkostnad_49_kr_strax_under_500(): 
    # Arrange 
    ordervarde = 499.99 
    # Act 
    svar = anropa("fraktkostnad", {"ordervarde": ordervarde}) 
    # Assert 
    assert svar.structured_content["result"] == 49

def test_fraktkostnad_fri_frakt_vid_500():
    # Arrange
    ordervarde = 500
    # Act
    svar = anropa("fraktkostnad", {"ordervarde": ordervarde})
    # Assert
    assert svar.structured_content["result"] == 0

def test_fraktkostnad_negativt_ordervarde_ger_fel():
    # Arrange
    ordervarde = -1
    # Act
    svar = anropa("fraktkostnad", {"ordervarde": ordervarde})
    # Assert
    assert svar.is_error

def test_exempel_rabattpris_via_mcp():
    svar = anropa("rabattpris", {"pris": 199, "procent": 15})
    assert not svar.is_error
    assert svar.structured_content["result"] == 169.15


# TODO (lektion 8): Testa ditt nya verktyg fraktkostnad. Förslag:
#   - ordervärde 499,99 ger 49.0 och 500 ger 0.0
#   - ett negativt ordervärde ger ett fel (svar.is_error)
