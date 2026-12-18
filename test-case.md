# Przypadki testowe (Test Cases) 


## TC-01: Rejestracja nowego użytkownika z normalizacją adresu e-mail

- **Powiązane testy automatyczne:** `test_register_user_returns_created_user_with_normalized_email`, `test_hash_password_returns_bcrypt_hash_different_from_plain_text`
- **Warunki wstępne:** Użytkownik o adresie `latmic@example.com` nie istnieje w bazie danych. Aplikacja jest uruchomiona.
- **Dane testowe:**
  - Imię: `Michal`
  - E-mail: `Latmic@Example.COM`
  - Hasło: `Elson123!`
- **Kroki:**
  1. Otwórz stronę główną aplikacji (`/`) lub endpoint `POST /users/` w Swagger UI.
  2. W formularzu rejestracji (prawy panel) wpisz podane dane testowe.
  3. Kliknij przycisk **„Utwórz konto”** (lub wykonaj żądanie `POST /users/`).
- **Oczekiwany rezultat:**
  - Zwracany jest status `201 Created` oraz komunikat o pomyślnym utworzeniu konta.
  - Zapisany adres e-mail zostaje znormalizowany do małych liter (`latmic@example.com`).
  - Odpowiedź API zawiera `id`, `email`, `first_name` oraz `created_at` i **nie zwraca** pola `password` (hasło w bazie jest zahashowane algorytmem bcrypt).

---

## TC-02: Blokada rejestracji na zajęty adres e-mail (niezależnie od wielkości liter)

- **Powiązane testy automatyczne:** `test_register_user_returns_conflict_for_duplicate_email`
- **Warunki wstępne:** W bazie danych istnieje już konto z adresem `latmic@example.com`.
- **Dane testowe:**
  - Imię: `Michal`
  - E-mail: `LATMIC@example.com`
  - Hasło: `Elson123!`
- **Kroki:**
  1. Przejdź do formularza rejestracji (`/`) lub wywołaj `POST /users/`.
  2. Wprowadź powyższe dane testowe (adres e-mail zapisany wielkimi literami).
  3. Kliknij **„Utwórz konto”**.
- **Oczekiwany rezultat:**
  - System odrzuca rejestrację ze statusem `409 Conflict`.
  - Wyświetlany jest komunikat błędu informujący, że użytkownik o podanym adresie e-mail już istnieje.
  - W bazie danych nie powstaje duplikat konta.

---

## TC-03: Logowanie użytkownika poprawnymi danymi

- **Powiązane testy automatyczne:** `test_login_user_returns_bearer_token_for_valid_credentials`, `test_verify_password_returns_true_for_matching_password`
- **Warunki wstępne:** W bazie istnieje zarejestrowany użytkownik `latmic@example.com` z hasłem `Elson123!`. Tester jest wylogowany.
- **Dane testowe:**
  - E-mail: `latmic@example.com`
  - Hasło: `Elson123!`
- **Kroki:**
  1. Otwórz stronę logowania (`/`) lub endpoint `POST /users/login`.
  2. Wpisz poprawny adres e-mail i hasło.
  3. Kliknij przycisk **„Zaloguj się”**.
- **Oczekiwany rezultat:**
  - Backend zwraca status `200 OK` oraz obiekt JSON zawierający niepusty `access_token` i `token_type: "bearer"`.
  - Token zostaje zapisany w `localStorage`.
  - Użytkownik zostaje automatycznie przekierowany na stronę pulpitu (`/dashboard`).

---

## TC-04: Dostęp do chronionego profilu i odrzucenie nieprawidłowego lub wygasłego tokenu

- **Powiązane testy automatyczne:** `test_get_current_user_returns_profile_for_valid_token`, `test_create_access_token_and_verify_access_token_roundtrip`, `test_verify_access_token_raises_for_expired_token`
- **Warunki wstępne:** Użytkownik `alice@example.com` (imię `Alice`) jest zarejestrowany i zalogowany (posiada aktywny token JWT).
- **Dane testowe:**
  - Poprawny nagłówek: `Authorization: Bearer <aktualny_token>`
  - Niepoprawny/wygasły nagłówek: `Authorization: Bearer <wygasly_lub_bledny_token>`
- **Kroki:**
  1. Wywołaj `GET /users/me` z poprawnym tokenem Bearer.
  2. Następnie wywołaj `GET /users/me` bez nagłówka `Authorization` lub z wygasłym/zmodyfikowanym tokenem.
  3. W przeglądarce usuń token z `localStorage` i spróbuj wejść bezpośrednio na `/dashboard`.
- **Oczekiwany rezultat:**
  - Dla poprawnego tokenu `GET /users/me` zwraca `200 OK` oraz dane profilu (`email: "alice@example.com"`, `first_name: "Alice"`).
  - Dla brakującego lub wygasłego tokenu `GET /users/me` zwraca `401 Unauthorized`.
  - Próba wejścia na `/dashboard` bez tokenu przekierowuje użytkownika z powrotem na stronę logowania (`/`).

---

## TC-05: Dodanie nowej kategorii z poprawną nazwą i kolorem HEX

- **Powiązane testy automatyczne:** `test_create_category_makes_it_available_in_category_list`, `test_category_create_accepts_valid_name_and_hex_color`
- **Warunki wstępne:** Użytkownik jest zalogowany. Kategoria o nazwie `Transport` nie istnieje jeszcze w bazie.
- **Dane testowe:**
  - Nazwa: `Transport`
  - Kolor: `#10B981`
- **Kroki:**
  1. Przejdź do zakładki **Kategorie** (`/kategorie`) lub użyj `POST /categories/`.
  2. W sekcji „Nowa kategoria” wpisz nazwę `Transport` i wybierz kolor `#10B981`.
  3. Kliknij **„+ Dodaj”**.
  4. Odśwież listę kategorii (lub wywołaj `GET /categories/`).
- **Oczekiwany rezultat:**
  - Backend zwraca status `201 Created` z utworzoną kategorią.
  - Kategoria `Transport` z kolorem `#10B981` pojawia się na liście „Twoje kategorie” (oraz w odpowiedzi `GET /categories/`).

---

## TC-06: Walidacja formularza kategorii (pusta nazwa oraz nieprawidłowy format koloru HEX)

- **Powiązane testy automatyczne:** `test_category_create_rejects_empty_name`, `test_category_create_rejects_invalid_hex_color`
- **Warunki wstępne:** Dostęp do Swagger UI (`POST /categories/`) oraz ekranu **Kategorie** (`/kategorie`).
- **Dane testowe:**
  - Przypadek A: `{"name": "", "color": "#4F46E5"}`
  - Przypadek B: `{"name": "Food", "color": "red"}`
- **Kroki:**
  1. W Swagger UI wyślij żądanie `POST /categories/` z danymi z Przypadku A (pusta nazwa).
  2. Wyślij żądanie `POST /categories/` z danymi z Przypadku B (kolor niebędący kodem HEX).
  3. Dodatkowo na stronie `/kategorie` kliknij **„+ Dodaj”** z pustym polem nazwy.
- **Oczekiwany rezultat:**
  - Dla obu niepoprawnych żądań API zwraca błąd walidacji `422 Unprocessable Entity`.
  - Na froncie wyświetla się komunikat walidacji (np. „Podaj nazwę kategorii”).
  - Żadna z niepoprawnych kategorii nie zostaje zapisana w bazie.

---

## TC-07: Blokada utworzenia kategorii o zduplikowanej nazwie

- **Powiązane testy automatyczne:** `test_create_category_returns_conflict_for_duplicate_name`
- **Warunki wstępne:** W bazie danych istnieje już kategoria o nazwie `Food`.
- **Dane testowe:**
  - Nazwa: `Food`
  - Kolor: `#FF0000`
- **Kroki:**
  1. Przejdź do sekcji **Kategorie** (`/kategorie`) lub wywołaj `POST /categories/`.
  2. Wpisz nazwę `Food`, wybierz kolor `#FF0000` i zatwierdź formularz.
- **Oczekiwany rezultat:**
  - Backend odrzuca żądanie statusem `409 Conflict` z komunikatem informującym, że kategoria `Food` już istnieje.
  - Na liście kategorii nie pojawia się druga pozycja o tej samej nazwie.

---

## TC-08: Blokada usunięcia kategorii, do której przypisane są wydatki

- **Powiązane testy automatyczne:** `test_delete_category_returns_conflict_when_expenses_are_linked`
- **Warunki wstępne:** Istnieje kategoria `Health` oraz co najmniej jeden wydatek przypisany do tej kategorii.
- **Dane testowe:**
  - Kategoria: `Health` (z powiązanym wydatkiem)
- **Kroki:**
  1. Przejdź na stronę **Kategorie** (`/kategorie`).
  2. Na karcie kategorii `Health` kliknij ikonę kosza (usuń) i potwierdź operację (lub wywołaj `DELETE /categories/{category_id}`).
  3. Sprawdź listę kategorii (`GET /categories/`).
- **Oczekiwany rezultat:**
  - Backend zwraca status `409 Conflict` z informacją, że nie można usunąć kategorii posiadającej powiązane wydatki.
  - Kategoria `Health` pozostaje nienaruszona na liście kategorii.

---

## TC-09: Dodanie nowego wydatku oraz walidacja kwoty i przyszłej daty

- **Powiązane testy automatyczne:** `test_create_expense_returns_expense_with_nested_category`, `test_create_expense_returns_bad_request_for_future_date`, `test_expense_create_accepts_valid_expense_data`, `test_expense_create_rejects_non_positive_amount`, `test_expense_create_rejects_more_than_two_decimal_places`
- **Warunki wstępne:** Użytkownik jest zalogowany i istnieje kategoria `Fuel` (`#F59E0B`).
- **Dane testowe:**
  - Poprawny wydatek: kwota `120.50`, data: dzisiejsza, kategoria: `Fuel`, opis: `Gas station`
  - Błędna kwota 1: `0.00` (niedodatnia)
  - Błędna kwota 2: `12.345` (więcej niż 2 miejsca po przecinku)
  - Błędna data: jutrzejsza (data z przyszłości)
- **Kroki:**
  1. Kliknij **„+ Dodaj wydatek”** (lub użyj `POST /expenses/`).
  2. Spróbuj zapisać wydatek z kwotą `0.00`, następnie z `12.345` (przez API) oraz z jutrzejszą datą.
  3. Następnie wprowadź poprawne dane (`120.50`, dzisiejsza data, kategoria `Fuel`, opis `Gas station`) i kliknij **„Zapisz”**.
- **Oczekiwany rezultat:**
  - Próby z kwotą `0.00` lub `12.345` są odrzucane (`422 Unprocessable Entity` na API / błąd walidacji w modalu).
  - Próba z datą z przyszłości jest odrzucana (`400 Bad Request` na API / blokada w polu daty i komunikat błędu w modalu) — żaden rekord nie trafia do bazy.
  - Dla poprawnych danych backend zwraca `201 Created` z zagnieżdżonym obiektem kategorii (`category.name == "Fuel"`), a wydatek natychmiast pojawia się na Pulpicie (wykres, suma, „Ostatni wydatek”) i w Historii.

---

## TC-10: Usunięcie istniejącego wydatku z historii

- **Powiązane testy automatyczne:** `test_delete_expense_removes_it_from_expense_list`
- **Warunki wstępne:** Użytkownik jest zalogowany. W bieżącym miesiącu istnieje zapisany wydatek (np. `Gas station` na kwotę `120,50 zł`).
- **Dane testowe:**
  - Istniejący wydatek w tabeli na stronie `/historia` (lub jego `expense_id` dla `DELETE /expenses/{expense_id}`).
- **Kroki:**
  1. Przejdź do zakładki **Historia** (`/historia`).
  2. Najedź kursorem na wiersz z wybranym wydatkiem i kliknij ikonę usuwania (kosz).
  3. W oknie potwierdzenia kliknij **„Tak, usuń”** (lub wywołaj `DELETE /expenses/{expense_id}`).
  4. Sprawdź listę wydatków oraz podsumowanie na Pulpicie (`/dashboard`).
- **Oczekiwany rezultat:**
  - Backend zwraca status `204 No Content`.
  - Wydatek znika z tabeli w Historii (oraz z odpowiedzi `GET /expenses/`).
  - Łączna suma wydatków w stopce tabeli oraz statystyki i wykres na Pulpicie zostają automatycznie przeliczone.
