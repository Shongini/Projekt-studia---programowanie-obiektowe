# Watch object model — educational Python exercise

An introductory OOP program that defines `Zegarek` (Watch) with brand, model, production year, color and size. The console collects those attributes and prints descriptions. The original implementation is retained without functional modernization. All following sample data is synthetic.

```mermaid
classDiagram
  class Zegarek {
    marka
    model
    rokprodukcji
    kolor
    rozmiar
    producent()
    wyprodukowanie()
    barwa()
    wielkosc()
  }
```

Enter `Fictional`, `Demo-01`, `2020`, `Blue`, `30` when prompted. The program displays the supplied values and prints its interpretation. `producent` displays brand/model; `wyprodukowanie` compares a year against hard-coded 2022 and 2004; `barwa` prints a message based on exact Polish color text; `wielkosc` compares size to 32. The original logic includes an independent `if` followed by an `if/else` that can print contradictory age messages, a stale base year, inconsistent size units, and a gender inference from size. These limitations are recorded for Phase 5, with no endorsement of these assumptions. Input validation is limited and prompts run at module import.

Run the original Python file interactively, or `python -m unittest discover -s tests -v` to characterize the class without invoking prompts. Historical academic PDFs and screenshots were removed from the current revision; permissions and history cleanup remain separate decisions.
