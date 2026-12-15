"""Milstolpe lektion 8 – kontrolleras med:  make milstolpe L=8"""

import ast

import pytest

from tests.milestones.hjalp import ROOT, ai_log_posts, own_tests, run_pytest, summary

pytestmark = [pytest.mark.milestone, pytest.mark.milestone_l8]


def _tools():
    import asyncio

    from mcp import Client

    from mcp_server.server import mcp

    async def run():
        async with Client(mcp) as client:
            return {t.name: t.description or "" for t in (await client.list_tools()).tools}

    from concurrent.futures import ThreadPoolExecutor

    with ThreadPoolExecutor(max_workers=1) as pool:
        return pool.submit(asyncio.run, run()).result()


def test_l8_servern_har_ett_nytt_verktyg_med_beskrivning():
    tools = _tools()
    new = set(tools) - {"rabattpris", "sok_produkter"}
    assert new, "Servern har bara de två givna verktygen. Lägg till fraktkostnad (TODO i mcp_server/server.py)."
    short = [name for name in new if len(tools[name].strip()) < 20]
    assert not short, f"Skriv en tydlig beskrivning (docstring) för: {', '.join(short)}. Den är vad AI-klienten läser."


def test_l8_eget_test_for_det_nya_verktyget():
    new = set(_tools()) - {"rabattpris", "sok_produkter"}
    own = own_tests("tests/unit/test_mcp_server.py")
    assert own, "Skriv minst ett eget test i tests/unit/test_mcp_server.py."
    text = (ROOT / "tests" / "unit" / "test_mcp_server.py").read_text(encoding="utf-8")
    assert any(f'"{name}"' in text or f"'{name}'" in text for name in new), "Ditt test ska anropa det nya verktyget via anropa(...)."
    result = run_pytest("tests/unit/test_mcp_server.py", "-q")
    assert result.returncode == 0, summary(result)


def test_l8_ingen_gammal_fastmcp_import():
    offenders = []
    for path in ROOT.rglob("*.py"):
        if ".venv" in path.parts:
            continue
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.ImportFrom) and node.module and "fastmcp" in node.module:
                offenders.append(str(path.relative_to(ROOT)))
    assert not offenders, f"Importen av FastMCP fungerar inte i mcp version 2. Använd MCPServer. Hittad i: {', '.join(offenders)}"


def test_l8_ai_loggen_om_playwright_mcp():
    posts = ai_log_posts()
    text = (ROOT / "ai" / "AI-logg.md").read_text(encoding="utf-8").split("## Mina poster", 1)[-1]
    assert any("Lektion 8" in p for p in posts), "Skriv en post i ai/AI-logg.md för lektion 8 (rubriken ska innehålla 'Lektion 8')."
    assert "Playwright MCP" in text, "Posten ska handla om när du använde Playwright MCP mot butiken."
