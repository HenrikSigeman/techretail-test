# Felsökning

> Del av inlämningen (lektion 7, F3 och Kp3). Följ kursens felsökningsprocess: reproducera → avgränsa → hypotes → bevis → åtgärd och verifiering.
> Skriv kort. Varje påstående ska ha ett bevis: en körning, en trace, en logg eller ett mätvärde.

## 1. Eriks kundvagnstest

### Reproducera och mät

*Hur många av 20 körningar blev röda före rättningen? Kommando och resultat.*

### Avgränsa och hypotes

*Vilken nivå, vilken del av sidan? Vilken hypotes prövade du först?*

### Fem varför

*Från symptom till rotorsak. Fråga "varför?" upp till fem gånger.*

1. Varför blev testet rött?
2. Varför …
3. Varför …

### Åtgärd och bevis

*Vad ändrade du, och varför rättar det rotorsaken och inte symptomet? Bevis: 20 av 20 gröna.*

## 2. Klassning av CI-fel

*Klassa de tio felen i `felsokning/ci-feldataset/urval-10.csv` (kolumnerna min_kategori och motivering). Kör `make trafsakerhet`.*

| Mått | Värde |
|---|---|
| Träffsäkerhet för min klassning | |
| Vilka fel klassade jag fel, och varför? | |

*Hur skulle du klassa alla 205 fel i datasetet utan att läsa vart och ett? Vilka signaler i körningarna (commit, ändrade filer, andra tester i samma körning) hjälper?*

## 3. Andra fynd

*Till exempel ett test som är grönt fast det inte testar något. Vad hittade du, och vad föreslår du?*
