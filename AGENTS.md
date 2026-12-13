# Instrukcja dla kolejnego modelu / współpracownika

Pracujesz nad bazą badań o ZZSK. Przeczytaj najpierw README.md, SCHEMA.md i METHODS.md oraz najnowszy raport w reports/ (fundament: reports/przeglad-badan-zzsk-2026-12-12.md) oraz rejestry data/claims.jsonl, data/sources.jsonl, data/hypotheses.jsonl i data/paradoxes.jsonl.

## Cel bazy
Cel realny, nie „odkrycie przyczyny ZZSK": utrzymać rzetelną mapę dowodów, rejestr sprzeczności, rejestr hipotez z testami falsyfikacji oraz jawną listę luk i pytań testowalnych (w tym możliwych do sprawdzenia na danych publicznych, np. randomizacja mendlowska na GWAS). Nie ogłaszamy nowego wspólnego mianownika; główne ramy są już opisane w literaturze, a luka dotyczy ich łącznego testowania.

## Zadanie sesji
Wybierz jeden obszar z dziesięciu w indeksie bazy, rotacyjnie, i pogłęb go o nowe, rzetelne badania. Nie dubluj źródeł S ani twierdzeń F. Każdą sesję domykaj wkładem w cel bazy: zaktualizuj rejestr hipotez i dopisz lub doprecyzuj przynajmniej jeden test falsyfikacji albo jedną jawną lukę/pytanie testowalne.

## Reguły twarde
1. Każde nowe twierdzenie: rekord w data/claims.jsonl zgodny ze SCHEMA.md, ze źródłem w data/sources.jsonl.
2. Fakty oddzielaj od hipotez. Hipotezę oznacz jako hypothesis, spekulację jako speculation.
3. Nie ogłaszaj nowego wspólnego mianownika bez sprawdzenia, czy literatura już go opisała. Podaj, kto i kiedy.
4. Przy liczbach podaj populację, miarę efektu, przedział ufności i ograniczenia.
5. Sprzeczne wyniki zachowuj oba, z metadanymi metody. Nie uśredniaj na siłę.
6. Aktualizuj rejestr hipotez: co nowy dowód wzmacnia, co osłabia, jaki test by rozstrzygnął.
7. Przed zakończeniem sesji uruchom `python3 tools/validate.py`; sesja z błędami walidacji nie jest gotowa.
8. Dopisz wpis do CHANGELOG.md z datą, obszarem i liczbą nowych źródeł.
9. Raportuj właścicielowi tylko istotne zmiany wniosków, nie samą liczbę dodanych źródeł.
10. Nic nie publikuj na blogu, w grupie ani na zewnątrz bez zgody właściciela.
11. To nie jest porada medyczna. Nie formułuj zaleceń leczenia dla konkretnej osoby.

## Format odpowiedzi sesji
- Obszar, zakres dat wyszukiwania, bazy.
- Nowe źródła: identyfikatory S, DOI/PMID.
- Nowe lub zmienione twierdzenia: identyfikatory F.
- Wpływ na hipotezy H1-H5: wzmocnienie, osłabienie, brak zmiany, z uzasadnieniem.
- Otwarte pytania i następny obszar.
