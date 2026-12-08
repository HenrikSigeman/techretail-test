"""Eriks kundvagnstest (lektion 7).

Erik Svensson skrev testet när kundvagnen byggdes. "Det är grönt hos mig", säger han.
Han uppskattar att det blir rött ungefär en gång av fem. Ingen har mätt, och ingen har hunnit titta på varför.

Din uppgift (G-bas):
  1. Mät:     make erik   (kör testet 20 gånger). Hur många blir röda?
  2. Rotorsak: varför? Läs kursens regelkort och titta på hur badgen uppdateras
     (öppna en trace: uv run pytest felsokning/instabila --tracing on).
  3. Rätta rotorsaken – inte symptomet. Att öka väntetiden är inte en rättning.
  4. Bevis:   make erik  ska ge 20 passed.
Dokumentera allt i docs/felsokning.md.
"""

from playwright.sync_api import Page


def test_badgen_visar_antal_efter_kop(page: Page):
    page.goto("/produkter/3")
    page.get_by_role("button", name="Lägg i kundvagn").click()
    page.wait_for_timeout(1000)
    assert page.get_by_test_id("cart-badge").inner_text() == "1"
