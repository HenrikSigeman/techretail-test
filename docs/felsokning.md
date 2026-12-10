# Felsökning

> Del av inlämningen (lektion 7, F3 och Kp3). Följ kursens felsökningsprocess: reproducera → avgränsa → hypotes → bevis → åtgärd och verifiering.
> Skriv kort. Varje påstående ska ha ett bevis: en körning, en trace, en logg eller ett mätvärde.

## 1. Eriks kundvagnstest

### Reproducera och mät

*Hur många av 20 körningar blev röda före rättningen? Kommando och resultat.*

| körning # | Antalet körningar | Antalet fel | Antalet lyckade |
| --- | --- | --- | -- |
| 1 | 20 | 4 | 16 |
| 2 | 20 | 4 | 16 |


Efter körning av kommande "make erik" (uv run pytest felsokning/instabila --count 20 -q):
Körning 1 tog 24.26 sekunder och gav 4 failed och 16 passed.
Körning 2 tog 25.25 sekunder och gav 4 failed och 16 passed.
Vid båda körningarna så skrevs följande error associerade med de röda testerna:
AssertionError: assert '0' == '1'
Resultatet visar att vid var 5:e körning så ändras inte antalet produkter i kundkorgen en sekund efter att "lägg till i kundvagn"-knappen trycktes på. Ett test som lyckas och misslyckas ibland med samma kod och i samma miljö är defintionen av ett instabilt test.



### Avgränsa och hypotes

*Vilken nivå, vilken del av sidan? Vilken hypotes prövade du först?*
Testfel vid hämtning av kundvagnen. I den genererade tracen så bekräftas det att varan är lagd i kundvagnen (svarskod 201) men antalet varor i kundvagnen är fortfarande 0. Då sidan försöker att hämta information av kundens kundkorg men blir avbruten innan den fått svar är min hypotes att testet avslutas för tidigt (api/cart/summary har statuskod cancelled).

### Fem varför

*Från symptom till rotorsak. Fråga "varför?" upp till fem gånger.*

1. Varför blev testet rött?
Svar: För att det uppstår AssertionError: assert '0' == '1'
Bevis: Terminal-log efter test.
2. Varför uppstår AssertionError: assert '0' == '1'?
Svar: För att testet läser av kundvagnens inner-text och förväntar sig 1 men där står 0 istället.
Bevis: kod rad 22
3. Varför står där 0 istället för 1 i testresultatet?
Svar: För att efter att produkten är lagd i kundvagnen så försöker sidan hämta summary av kundvagnen, däribland antalet produkter i kundvagnen, men blir cancelled på grund av handlingen "Wait for timeout 1.0s"
Bevis: Trace visar nätverkshandlingar samt handlingar utförda av testet.
4.  Varför stoppar "Wait for Timeout" att Summary hämtar värdena från kundvagnen?
Svar: Att hämta Summary från kundvagnerna tar mellan 521.5 och 1017.7, alltså blir summary cancelled när svarstiden överskrider 1000ms.
Bevis: curl -sD - -o /dev/null http://127.0.0.1:8000/api/cart/summary | grep server-timing
5. Varför är testet skrivet så att gränsen satt på 1000ms?
Svar: 1000ms är under den gräns som Techretail har satt på funktionen, som är 2000ms. Det kan ha fungerat utan fel på en lokal version av sidan.
Hypotes.

Rotorsak: 
Testet bryter mot regel 5: Inga fasta väntetider. I detta fall så gör det testet instabilt eftersom att den väntar på en specifik tid istället för en förändring. 

### Åtgärd och bevis

*Vad ändrade du, och varför rättar det rotorsaken och inte symptomet? Bevis: 20 av 20 gröna.*

Min ändring bytte ut rad 22 "assert" till "expect" som väntar på ändringen istället för att vänta en viss tid. Det rättar rotorsaken som var att en fast väntetid på 1000ms var ibland för kort för att vänta på svaret från anropet till kundvagnen. En längre fast väntetid hade inte heller löst problemet eftersom att det fortfarande hade brutit mot regel 5 "inga fasta väntetider", och hade blivit röd om anropet tagit ännu längre tid. Många test med fasta väntetider gör också att vi slösar tid på att vänta på resultat som kanske redan finns redo att hämta. Att köra testet igen tills det blir grönt är inte heller ett alternativ eftersom att grundorsaken fortfarande inte är löst och kommer att resultera i röda test vid andra tillfällen.
Bevis: Efter ändring så är 20 av 20 test gröna.

## 2. Klassning av CI-fel

*Klassa de tio felen i `felsokning/ci-feldataset/urval-10.csv` (kolumnerna min_kategori och motivering). Kör `make trafsakerhet`.*

| Mått | Värde |
|---|---|
| Träffsäkerhet för min klassning | 50% efter första raden. 90% efter sammanhanget |
| Vilka fel klassade jag fel, och varför? | F033 & F035: Felen uppstod först efter att kassatesterna introducerades, och det testade värdet stämde inte överens med TR-15. F86 & F123: Felet uppstod först efter den nya fraktberäkningen, inte efter en ändring i testen. F193: Felet berodde på att webbsidan inte alltid svarade i tid för testet, och att testet blev grönt ibland i samma commit.|

*Hur skulle du klassa alla 205 fel i datasetet utan att läsa vart och ett? Vilka signaler i körningarna (commit, ändrade filer, andra tester i samma körning) hjälper?*
Gruppera alla test med samma första rad och börja med att ta reda på efter vilken commit som felet först uppstod. Sedan undersöker jag felen i följande ordning: Har alla andra tester i samma körning problem med att koppla upp sig till butiken så är det sannolikt ett miljöfel, och butiken inte är startad. Har problemet uppstått efter att en commits ändrade fil är en av testfilerna så är det sannolikt ett testfel, och är den ändrade filen en produktionsfil så är det sannolikt ett produktfel. Om ett test ibland blir grönt och ibland rött i samma commit så är det ett instabilt test.
Vid ett nytt eller nyss ändrat test som blir rött så bör jag jämföra med kraven innan jag ger den en kategori.

## 3. Andra fynd

*Till exempel ett test som är grönt fast det inte testar något. Vad hittade du, och vad föreslår du?*
