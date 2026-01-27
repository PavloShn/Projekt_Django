# Projekt Django Food Ordering System
## Opis projektu

**Food Ordering System** to aplikacja backendowa (REST API), która automatyzuje proces składania zamówień w restauracjach.  
System eliminuje najczęstsze problemy organizacyjne, takie jak błędy w zamówieniach, brak kontroli nad statusem realizacji czy nieczytelna komunikacja między klientem a restauracją.

Aplikacja umożliwia:
- klientom przeglądanie restauracji, menu oraz składanie zamówień,
- restauracjom i administratorom zarządzanie zamówieniami oraz ich statusami.

System dba o poprawność danych, pilnuje logiki biznesowej i zapewnia, że każde zamówienie jest jednoznacznie przypisane do użytkownika oraz restauracji.

---

## Jak to działa?
### Przygotowanie danych przez restaurację

Administrator dodaje:
- restauracje,
- menu,
- produkty (np. pizza, napoje, zestawy).

Każdy produkt posiada:
- cenę,
- informację o dostępności.

---

### Przeglądanie oferty

Klient może:
- wyświetlić listę restauracji,
- zobaczyć dostępne menu,
- przeglądać produkty wraz z cenami.

System pokazuje wyłącznie:
- aktywne restauracje,
- aktywne menu,
- dostępne produkty.

---

### Składanie zamówienia

Klient wybiera produkty oraz ich ilość i wysyła zamówienie przez API.

System:
- automatycznie tworzy zamówienie,
- przypisuje je do zalogowanego użytkownika,
- oblicza łączną cenę zamówienia,
- ustawia początkowy status zamówienia jako **NEW**.

---

### Zarządzanie zamówieniami (klient)

Klient ma dostęp wyłącznie do swoich zamówień i może:
- zobaczyć listę swoich zamówień,
- sprawdzić szczegóły konkretnego zamówienia.

---
### Zmiana statusu zamówienia

Zmiana statusu zamówienia  
(**NEW → IN_PROGRESS → DELIVERED**)  
jest możliwa **wyłącznie przez administratora**.

Dzięki temu:
- klient nie ma wpływu na proces realizacji,
- system działa podobnie jak rzeczywiste aplikacje dostawcze.

---
