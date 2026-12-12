# Changelog

## 2026-12-12 — sesja obszaru 9 (palenie i czynniki środowiskowe)
- Obszar 9 wybrany jako najsłabiej pokryty: przed sesją 2 źródła (S36, S37) i 1 twierdzenie (F25), zero danych o środowisku poza paleniem.
- Nowe źródła: 22 (S46-S67); uzupełniono rekordy S36 i S37 z raportu fundamentu (PMID/DOI zweryfikowane w PubMed).
- Twierdzenia: F025 (dopisany do rejestru i rozszerzony o S54), nowe F029-F045 (17 rekordów; razem z F025 18; 5 oznaczonych jako contested, 2 jako hypothesis).
- Hipotezy: zaktualizowano supporting i falsification_test w H1, H3, H5; H2 i H4 bez zmian.
- Istotna zmiana wniosku: wpływ palenia na odpowiedź na TNFi jest sporny (F032 vs F033), a wpływ na kostnienie spójny (F025). Otyłość pogarsza odpowiedź na TNFi, ale według MR nie powoduje ZZSK (F038, F040). Brak jakiegokolwiek RCT rzucania palenia w SpA (F036).
- Raport sesji: reports/sesja-2026-12-12-obszar-9.md.


## 2026-12-12 — integracja rejestrów
- Połączono kompletną paczkę rejestrów F001-F028/S01-S45/P1-P12 z sesją obszaru 9 innego modelu (PR #1: S46-S67, F029-F045) bez kolizji identyfikatorów; F025, S36 i S37 zastąpiono rozszerzonymi wersjami z PR #1.

## 2026-12-12
- Fundament: pogłębiony przegląd badań, 45 źródeł, identyfikatory F/P/H/S, hipotezy H1-H5.
- Wniosek: literatura już opisała główne ramy, najmocniejszy model H1+H3 z modułem H2.
- Profesjonalizacja: README, AGENTS, SCHEMA, METHODS, rejestry JSONL, cotygodniowe sesje w soboty.

## 2026-12-12 (korekta rejestrów, przygotowana lokalnie)
- Rejestry uzupełnione z raportu fundamentu: claims 2 → 28 (F001-F028), sources 1 → 45 (S01-S45), dodano paradoxes.jsonl (P1-P12) i powiązania hipotez z twierdzeniami.
- Naprawiono ścieżki do raportu w README i AGENTS (były spoza repo), dodano PROMPT.md i tools/validate.py.
- README: repo publiczne, licencja nadal do decyzji właściciela.
