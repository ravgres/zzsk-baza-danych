# Schema bazy ZZSK

Format danych: JSON Lines, UTF-8, jeden rekord na linię. Identyfikatory stabilne, nigdy nieużywane ponownie.

## claims.jsonl
Pola: id (F001; alias F1 z raportu), alias, type (fact|correlation|hypothesis|speculation), area (1-10), claim_pl, claim_en (null = do przetłumaczenia), population (null = do uzupełnienia), effect (miara i wartość, null = liczby w claim_pl), ci95, sources [S01], certainty (high|moderate|low|very_low), status (active|contested|superseded), superseded_by, checked_at (YYYY-MM-DD), notes.

## sources.jsonl
Pola: id (S01), authors, year, title, journal, doi, pmid, pmcid, url, study_type (wartość ze słownika poniżej albo null = nieustalony z raportu), n, population, checked_at, access (full_text|abstract|index), notes. Pola null oznaczają brak danych w źródle ekstrakcji, nie zero ani brak badania.


### Słownik study_type
| Wartość | Znaczenie |
|---|---|
| systematic_review | przegląd systematyczny bez metaanalizy ilościowej |
| meta_analysis | metaanaliza (zwykle z przeglądem systematycznym) |
| rct | badanie z randomizacją, także analizy post hoc i zbiorcze danych RCT (zaznaczyć w notes) |
| cohort | kohorta prospektywna lub retrospektywna, rejestr |
| case_control | badanie przypadek-kontrola, także zagnieżdżone i GWAS przypadek-kontrola |
| case_crossover | przypadek-skrzyżowanie: chory jest własną kontrolą w różnych oknach czasu |
| cross_sectional | badanie przekrojowe na danych indywidualnych |
| ecological | analiza na poziomie populacji/regionów, bez danych indywidualnych (ryzyko błędu ekologicznego) |
| mendelian_randomization | randomizacja mendlowska na danych GWAS |
| case_report | opis przypadku lub serii przypadków |
| animal | badanie na zwierzętach |
| in_vitro | badanie komórkowe/molekularne |
| review | przegląd narracyjny |
| editorial | artykuł redakcyjny, komentarz, list |
| guideline | rekomendacje, wytyczne |
| conference_abstract | abstrakt zjazdowy bez pełnej publikacji |
| secondary_source | omówienie bez recenzji (blog, serwis); zastąpić źródłem pierwotnym, gdy to możliwe |

access: full_text = przeczytano pełny tekst; abstract = abstrakt; index = tylko metadane z indeksu (PubMed) albo dane przejęte z raportu.
Wartości słownika dodane 2026-12-12: case_crossover, ecological, mendelian_randomization, case_report, editorial, conference_abstract, secondary_source.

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

## questions.jsonl
Rejestr pytań testowalnych: proponowane testy, nie wyniki. Pola: id (Q01), area (1-10), type (np. mendelian_randomization), question_pl, question_en, exposure_pl, outcome_pl, instruments_pl, design_pl, interpretation_pl (co znaczy wynik dodatni i co zerowy), data_sources [S..] (publiczne zbiory/GWAS), relates_hypotheses [H..], relates_claims [F..], relates_paradoxes [P..], caveats_pl (ograniczenia, plejotropia, moc), status (open|answered|dropped), checked_at, notes. Walidator sprawdza unikalność id, area 1-10, status oraz istnienie wszystkich referencji S/F/H/P.
