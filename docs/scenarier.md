# Testscenarier från krav

> Del av inlämningen (lektion 5). Kedjan är: krav (TR-xx) → scenarier med hjälp av AI → granskade scenarier → automatiserade tester.
> Skriv på svenska i Gherkin: Egenskap, Scenario, Givet, När, Så, Och. Ange kravets ID ovanför varje scenario.
> Skriv minst 3 scenarier. Markera vad du ändrade efter granskningen.

**Prompt som användes:** `ai/prompts/01_scenarier_fran_krav.md` (se även posten i `ai/AI-logg.md`)

## Exempel (givet)

```gherkin
Egenskap: Fri frakt
  # TR-14
  Scenario: Frakt tas ut strax under gränsen
    Givet att kundvagnen innehåller varor för 499,99 kr efter rabatt
    När kunden går till kassan
    Så är frakten 49,00 kr
```

## Mina scenarier

```gherkin
Egenskap: Rabattkoder 
  # TR-13 
  Scenario: En ny giltig kod ersätter den tidigare 
    Givet att kunden har använt rabattkoden TECH10 
    När kunden använder rabattkoden VINTER15 
    Så gäller 15 % rabatt 
    Och rabattkoden TECH10 gäller inte längre 
  # TR-13 
  Scenario: En okänd kod avvisas 
    När kunden använder rabattkoden FINNSINTE 
    Så visas "Rabattkoden är ogiltig eller har gått ut." 
    Egenskap: Inloggning 
  # TR-03 
  Scenario: Okänd e-post ger samma besked som fel lösenord 
    När någon loggar in med en e-postadress som inte finns 
    Så visas "Fel e-post eller lösenord."

```

## Granskning

*Vad hallucinerade AI:n (funktioner som inte finns, fel gränsvärden)? Vad ändrade du, och varför? Vilka scenarier blev automatiserade tester, och var finns de?*

AI:n hittade på en rabattkod samt scenario när en kund får sitt konto spärrat. 
Det står inte i kravspecen, så jag tog bort de testen. 
AI:n missade att kontrollera vilken rabattkod som gällde efter att den nya rabattkoden applicerades. 
Jag lade till det från kravspec TR-13. 
Testet för en okänd kod väntade sig statuskoden 400. 
Kravet TR-13 anger ingen statuskod. 
API-dokumentationen och mitt test för SOMMAR20 säger 422, så jag ändrade facit.

| Scenario | Ändrat efter granskning? | Automatiserat i |
|---|---|---|
| En ny giltig kod ersätter den tidigare | Ja, testet kontrollerar kodens namn och procent | tests/api/test_ai_genererade.py::test_ny_giltig_rabattkod_ersatter_den_tidigare | 
| En okänd kod avvisas | Ja, 422 i stället för 400 | tests/api/test_ai_genererade.py::test_okand_rabattkod_avvisas | 
| Okänd e-post ger samma besked | Nej, rött när jag bröt det | tests/api/test_ai_genererade.py::test_okand_epost_ger_samma_besked_som_fel_losenord | 


# Fördjupning
F.1. Vilka påhitt försvann? Försvann något som var bra?
Påhittade rabattkoder och scenariot där en kund får sitt konto spärrat efter tre misslyckade inloggnisngrösök. När AI'n begår misstag med sina antaganden så kan man genom dessa identifiera svagheter med den nuvarande formuleringen. Exempelvis så hittade den på en statuskod, när en statuskod inte är dokumenterad.

F.2. Gränsvärdet för fri frakt (TR-14)
| Fall | Delsumma i kr | Efter rabatt i kr | Frakt i kr |
| --- | --- | --- | --- |
| Ingen kod, precis under gränsen | 499,00 kr | 499,00 kr | 49,00 kr |
| Ingen kod, precis på gränsen | 500,00 kr | 500,00 kr | 0,00 kr |
| Tech10 tar beloppet under gränsen | 550,00 kr | 495,00 kr | 49,00 kr |
| Tech10, exakt 500,00 kr efter rabatt | 555,55 kr | 500,00 kr | 0,00 kr |

F.3 Vilket påhitt hade kostat mest? Skriv tre meningar till Anna.
Scenario 2: SOMMAR25 är ingen riktig rabattkod och har aldrig funnits. Testet utför därför inget test på en utgången rabattkod och ger ett falskt grönt test. Om vi inte gör en bryt eller uppmärksammar detta på annat sätt så utförs inget test av utgångna rabattkoder, och i värsta fall så kan kunder fortstätta att använda dem efter att de har gått ut och utan att vi vet om att man kan göra det.

F.4 Vad mätte AI:n, och vad mätte den inte? Vad händer den dag kod nummer två slutar fungera? Vad gör ni innan ni godtar förslaget.
AI:n mätte en grön körning. Att testa flera stycken koder i samma test går emot regeln om att ett test mäter en sak. Om en kod (exempelvis nummer två) misslyckas så stoppas hela resten av testet. Vi bör därför parametisera testen så att de körs i sekvens med korrekt Arrange, Act och Assert, samt en fixture som städar upp inför och efter varje test.
Innan vi godtar förslaget måste vi prova att bryta testet.

# Fördjupning 5

test_api_order är på flera sätt ett värdelöst test.
Namnet är otydligt, och testet är fel utformat. Testet kommer alltid att bli grönt så länge svaret inte är kod 500.
Även om testet är förhållandevis snabbt så skapar den falsk trygghet hos utvecklarna.
Genererade AI-test måste alltid brytas för att kontrollera att de fungerar som de ska och att de uppfyller sina förväntningar. Ett sent påkommet fel kan kosta mycket tid att fixa, och det kan påverka kundernas upplevelse och därigenom försäljningen.
Fördelen med testet var att det gick mycket snabbt att generera med hjälp av AI. Nackdelen är att den behöver ändras för att kunna vara ett användbart test.
Att använda AI som verktyg för att generera tester kan vara väldigt effektivt, men man behöver lägga tid på att skriva ett kontextfönster, att granska resultatet och att manuellt bryta testen. I många fall är det fördelaktigt att låta en AI generera test på detta sätt, och utifall att man har tydligt definierade krav så kan det vara till fördel, men saknar man krav eller inte har tid och resurser för granskning och att bryta testen så bör man inte låta en AI skriva testerna åt en.

# Fördjupning 6 Varför räcker inte pseudonymisering?

Före anonymisering:
20261080,
Stefan Almqvist,
stefan.almqvist@example.net,
070-174 06 24,
Skolvägen 841,
47070,
Falun,
19820330-2396,
"Kunden ringde, personnummer 19820330-2396, vill byta adress."

Efter anonymisering:
20261080,
kund-421a5518ea651032@example.com,
Leif Olsson,
Furugatan 46,
49806,
Uppsala,
070-174 06 73,
19820318-2384,
"Kunden ringde, personnummer 19820330-****, vill byta adress."

Oförändrad data:
Ordernummer
Födelsedatum
Ärende

Nära data:
Telefonnummer (alla förutom de två sista siffrorna)

Det går fortfarande att koppla ihop ordernummret i loggen med den interna ordersystemet och därför bryter mot regeln "No Linkage)
Födelsedagen är också en svaghet då den kan peka ut en person (No Inference).
Raden kan därför inte räkna sig som anonym.

Ta bort ordernummer och dölj personnummer helt. Ingen fritext i ärenden.
Man förlorar koppling mellan system, men uppfyller istället kraven på anonymisering.
Ett förslag är att ärdenden som angår ordrar hamnar som en kommentar i själva ordern istället för i ett ärendesystem.
Ärenden som rör konton bör också läggas som anteckning där kontot är lagrat som en kommentar.
För statistik så bör endast de mest grundläggande av information sparas, exempelvis datum, ärendetyp och åtgärd (om det är utfört).