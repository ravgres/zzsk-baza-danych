# Schema bazy ZZSK

Format danych: JSON Lines, UTF-8, jeden rekord na linię. Identyfikatory stabilne, nigdy nieużywane ponownie.

## claims.jsonl
Pola: id (F001; alias F1 z raportu), alias, type (fact|correlation|hypothesis|speculation), area (1-10), claim_pl, claim_en (null = do przetłumaczenia), population (null = do uzupełnienia), effect (miara i wartość, null = liczby w claim_pl), ci95, sources [S01], certainty (high|moderate|low|very_low), status (active|contested|superseded), superseded_by, checked_at (YYYY-MM-DD), notes.

## sources.jsonl
Pola: id (S01), authors, year, title, journal, doi, pmid, pmcid, url, study_type (systematic_review|meta_analysis|rct|cohort|case_control|cross_sectional|animal|in_vitro|review|guideline|null = nieustalony z raportu), n, population, checked_at, access (full_text|abstract|index), notes. Pola null oznaczają brak danych w źródle ekstrakcji, nie zero ani brak badania.

## hypotheses.jsonl
Pola: id (H1), name_pl, statement_pl, explains [P1,P2], fails_to_explain [P3], already_described_by, first_described_year, supporting [F001], contradicting [F002], falsification_test, status (leading|plausible|weak|refuted), updated_at.

## Ocena pewności, uproszczony GRADE
- high: zgodne metaanalizy lub duże RCT.
- moderate: jedno duże badanie lub zgodne badania obserwacyjne.
- low: małe, sprzeczne lub pośrednie dowody.
- very_low: in vitro, zwierzęta, spekulacja.

## Obszary
1 genetyka, 2 mikrobiom i bariera jelitowa, 3 oś IL-23/IL-17/TNF, 4 przyczepy i biomechanika, 5 infekcje i mimikra, 6 limfocyty T/ILC, 7 kostnienie, 8 ból, 9 palenie i środowisko, 10 leczenie i biomarkery.

## paradoxes.jsonl
Pola: id (P1), paradox_pl, resolution_pl, sources [S01], status (open|resolved|refuted), updated_at.
