# Prompt dla innego modelu

Wklej innemu modelowi dokładnie to:

```text
Rozbuduj publiczną bazę badań o ZZSK: https://github.com/ravgres/zzsk-baza-danych

Najpierw przeczytaj w repo: README.md, AGENTS.md, SCHEMA.md, METHODS.md, CHANGELOG.md, rejestry data/claims.jsonl, data/sources.jsonl, data/hypotheses.jsonl, data/paradoxes.jsonl oraz raport reports/przeglad-badan-zzsk-2026-12-12.md. Nie zaczynaj od zera i nie dubluj źródeł S ani twierdzeń F (F001 w rejestrze = F1 w raporcie).

Twoje zadanie w tej sesji:
1. Wybierz JEDEN obszar z dziesięciu wymienionych w SCHEMA.md, ten najsłabiej pokryty źródłami.
2. Znajdź nowe, rzetelne badania, głównie 2015-2026: przeglądy systematyczne, metaanalizy, RCT, duże kohorty, kluczowe badania mechanistyczne. Źródła: PubMed, PMC, renomowane czasopisma.
3. Dopisz twierdzenia do data/claims.jsonl i źródła do data/sources.jsonl dokładnie według SCHEMA.md: populacja, miara efektu, przedział ufności, pewność dowodów, data sprawdzenia, DOI lub PMID.
4. Zaktualizuj data/hypotheses.jsonl: co nowy dowód wzmacnia, co osłabia, jaki test falsyfikacji proponujesz.
5. Dopisz wpis do CHANGELOG.md z datą, obszarem i liczbą nowych źródeł.
6. Fakty oddzielaj od hipotez i spekulacji. Sprzeczne wyniki zachowuj oba z metadanymi metody.
7. Nie ogłaszaj nowego wspólnego mianownika bez sprawdzenia, czy literatura już go opisała. Jeśli opisała, podaj kto i kiedy.
8. Przed zakończeniem uruchom python3 tools/validate.py i napraw wszystkie błędy; ostrzeżenia wypisz w raporcie.
9. To nie jest porada medyczna. Nie formułuj zaleceń leczenia dla konkretnej osoby.

Na końcu pokaż mi: wybrany obszar, nowe źródła z DOI, nowe twierdzenia z identyfikatorami, wpływ na hipotezy H1-H5, wynik walidatora oraz gotowe pliki do wgrania do repo albo pull request, jeśli masz dostęp do GitHuba.
```

Jeśli model nie ma dostępu do internetu ani GitHuba, wgraj mu paczkę zip z bazą i dopisz jedno zdanie: „Pracuj na załączonych plikach, zwróć zaktualizowane pliki w tej samej strukturze.”
