# Tolkning av lasttestet

> Del av inlämningen (lektion 6, K7). Skriv kort och konkret. Siffrorna kommer från `perf/k6/resultat.json` (skapas av `make k6`).

## Budget och resultat

| Mått | Budget (TR-19) | Mitt resultat | Inom budget? |
|---|---|---|---|
| Svarstid p95 | under 500 ms | | |
| Svarstid p99 | under 1 000 ms | | |
| Andel fel | under 1 % | | |

## Vad betyder resultatet för TechRetail?

*Klarar butiken Black Friday? Jämför med Marcus test i `perf/resultat/blackfriday_aterskapad.json`.*

## Var sitter flaskhalsen?

*Titta på svarshuvudet `Server-Timing` för `/api/products` (webbläsarens nätverksflik eller `curl -sD - -o /dev/null http://127.0.0.1:8000/api/products`). Hur många databasfrågor gör ett sök? Vad borde det vara?*

## Förslag och nästa steg

*Vad föreslår du? Hur visar du att åtgärden fungerade (mät före och efter)? Vad kostar testet i tid och energi?*
