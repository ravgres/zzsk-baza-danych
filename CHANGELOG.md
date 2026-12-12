# Changelog

## 2026-12-12 — rozszerzenie schematu i uzupełnienie rejestru źródeł
- SCHEMA.md: rozszerzono słownik study_type o case_crossover, ecological, mendelian_randomization, case_report, editorial, conference_abstract i secondary_source; dodano opis wartości access i pole notes w sources.jsonl.
- Przeklasyfikowano S60 i S61 (mendelian_randomization), S64 (ecological) oraz S65 (case_crossover).
- sources.jsonl: uzupełniono S01-S45 (42 nowe rekordy, przepisano S10; S36 i S37 były już dodane). Metadane zweryfikowano w PubMed dla 42 z 45. Bez PMID pozostają S07 i S16 (czasopisma nieindeksowane) oraz S25 (źródło wtórne). Wszystkie mają access=index, bo nie czytano ponownie abstraktów.
- Korekty względem raportu fundamentu (raport bez zmian, szczegóły w notes):
  - S10: rok 2018, nie 2019; dodano PMID.
  - S17: wskazany URL to przegląd o adalimumabie z 2007 r., nie badanie ATLAS (ATLAS: PMID 16802350).
  - S20: czasopismo Rheum Dis Clin North Am, nie Clin Rheumatol.
  - S21: Microb Pathog 2018, nie Clin Rheumatol.
  - S24: PMID 40353961 to Dokl Biochem Biophys 2025; DOI 10.47360/... z raportu dotyczy osobnej publikacji.
  - S25: źródło wtórne; źródło pierwotne dla F18 to Taurog 2009 (PMID 19565478).
  - S13, S29, S38, S39: identyfikacja pracy pierwotnej (S38 i S39 prawdopodobna, nie pewna).
- Wpływ na wnioski: brak zmiany wniosków. Liczby w F11 (ATLAS), F16 (seniprutug) i F26 (predyktory) wymagają sprawdzenia w źródłach pierwotnych.

## 2026-12-12 — sesja obszaru 9 (palenie i czynniki środowiskowe)
- Obszar 9 wybrany jako najsłabiej pokryty: przed sesją 2 źródła (S36, S37) i 1 twierdzenie (F25), zero danych o środowisku poza paleniem.
- Nowe źródła: 22 (S46-S67); uzupełniono rekordy S36 i S37 z raportu fundamentu (PMID/DOI zweryfikowane w PubMed).
- Twierdzenia: F025 (dopisany do rejestru i rozszerzony o S54), nowe F029-F045 (17 rekordów; razem z F025 18; 5 oznaczonych jako contested, 2 jako hypothesis).
- Hipotezy: zaktualizowano supporting i falsification_test w H1, H3, H5; H2 i H4 bez zmian.
- Istotna zmiana wniosku: wpływ palenia na odpowiedź na TNFi jest sporny (F032 vs F033), a wpływ na kostnienie spójny (F025). Otyłość pogarsza odpowiedź na TNFi, ale według MR nie powoduje ZZSK (F038, F040). Brak jakiegokolwiek RCT rzucania palenia w SpA (F036).
- Raport sesji: reports/sesja-2026-12-12-obszar-9.md.

## 2026-12-12
- Fundament: pogłębiony przegląd badań, 45 źródeł, identyfikatory F/P/H/S, hipotezy H1-H5.
- Wniosek: literatura już opisała główne ramy, najmocniejszy model H1+H3 z modułem H2.
- Profesjonalizacja: README, AGENTS, SCHEMA, METHODS, rejestry JSONL, cotygodniowe sesje w soboty.
