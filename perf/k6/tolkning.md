# Tolkning av lasttestet

> Del av inlämningen (lektion 6, K7). Skriv kort och konkret. Siffrorna kommer från `perf/k6/resultat.json` (skapas av `make k6`).

## Budget och resultat

| Mått | Budget (TR-19) | Mitt resultat | Inom budget? |
|---|---|---|---|
| Svarstid p95 | under 500 ms | 1680 ms | Nej |
| Svarstid p99 | under 1 000 ms | 1750 ms | Nej |
| Andel fel | under 1 % | 0.00% | Ja |

## Vad betyder resultatet för TechRetail?

*Klarar butiken Black Friday? Jämför med Marcus test i `perf/resultat/blackfriday_aterskapad.json`.*

Vid 200 samtidiga användare var p95 1680 ms och p99 1750 ms, 
så söket sprack budgeten. 
Andelen fel var 0 %, så butiken är långsam. 
I röktestet med en användare var p95 136.55 ms. 
Marcus test efter Black Friday visade p95 1 840 ms, 
och mitt resultat visar att vi inte uppfyller kraven.

## Var sitter flaskhalsen?

En sökning på hela sortimentet gör 61 databasfrågor 
enligt svarshuvudet x-query-count, och kategorin verktyg gör 21 . 
Det är en fråga för listan och 2 per produkt, 
ett mönster som kallas N+1. 
Under last på 200 samtidiga användare kan det ske ungefär 12 200 samtidigt. 


*Titta på svarshuvudet `Server-Timing` för `/api/products` (webbläsarens nätverksflik eller `curl -sD - -o /dev/null http://127.0.0.1:8000/api/products`). Hur många databasfrågor gör ett sök? Vad borde det vara?*

## Förslag och nästa steg

Erik bör se över de queries som skickas och istället göra det så att sidan bara skickar en databasfråga per produkt. Idag är listan och information om produkterna två separata söktningar.
Jag visar att det fungerade genom att testa innan ändringen, och sedan efter den och bara den ändringen 
med samma test och samma last. 
Det fulla lasttestet tar cirka 35 sekunder och belastar maskinen, 
så det körs vid varje release. Röktestet körs vid varje push.

*Vad föreslår du? Hur visar du att åtgärden fungerade (mät före och efter)? Vad kostar testet i tid och energi?*
