# ZZSK — baza badań i wspólny mianownik

Długoterminowa, wersjonowana baza wiedzy o zesztywniającym zapaleniu stawów kręgosłupa (ZZSK, ankylosing spondylitis, axial spondyloarthritis). Zaprojektowana tak, żeby mógł ją przetwarzać inny model AI albo człowiek bez znajomości historii rozmów.

## Cel
Mapa faktów, paradoksów i hipotez łączących genetykę, mikrobiom, układ odpornościowy, biomechanikę przyczepów, kostnienie i odpowiedź na leki. Szukanie wspólnego mianownika bez ogłaszania nowości, której literatura nie potwierdza.

## Jak czytać
1. `reports/` — raporty przeglądowe z datą, fundament: `../przeglad-badan-zzsk-2026-12-12.md`.
2. `data/claims.jsonl` — pojedyncze twierdzenia maszynowo czytelne, jedno na linię.
3. `data/hypotheses.jsonl` — rejestr hipotez H1-H5 i kolejnych.
4. `data/sources.jsonl` — źródła S01-S45 i kolejne, z DOI/PMID.
5. `SCHEMA.md` — format rekordów i oceny dowodów.
6. `METHODS.md` — strategia wyszukiwania i kryteria włączania.
7. `AGENTS.md` — instrukcja dla kolejnego modelu lub współpracownika.
8. `CHANGELOG.md` — co, kiedy i dlaczego zmieniono.

## Zasady
- Fakty, korelacje, hipotezy i spekulacje są oznaczone osobno.
- Każde twierdzenie ma źródło, datę sprawdzenia i ocenę pewności.
- Identyfikatory F (fakt), P (paradoks), H (hipoteza), S (źródło) są stabilne i nigdy nie są używane ponownie.
- Nowe dowody dopisuje się do istniejących identyfikatorów, nie tworzy duplikatów.
- To nie jest porada medyczna.

## Licencja i udostępnianie
Materiał roboczy Rafała Greśa. Przed publikacją: weryfikacja źródeł, usunięcie danych osobowych, decyzja o licencji, np. CC BY 4.0 dla tekstu i CC0 dla danych.
