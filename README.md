# Projekt číslo 3: automatizované testy – stránka: SauceDemo

Štyri automatizované testy web stránky [saucedemo.com] (https://www.saucedemo.com/) v Pythone pomocou **Playwright** a **pytest-playwright**.
Nastavenie prehliadača, prihlasovanie aj testy sú v jednom súbore `test_ondrej_saucedemo.py`.

## Testy

- `test_uspesne_prihlasenie` – platný používateľ sa prihlási a vidí 6 produktov
- `test_zablokovany_pouzivatel` – zablokovaný používateľ sa neprihlási a zobrazí sa chybová hláška
- `test_kompletny_nakup` – nákup dvoch produktov vrátane kontroly súčtu cien a potvrdenia objednávky
- `test_zoradenie_podla_ceny` – zoradenie cien od najnižšej po najvyšiu 'Price (low to high)'

## Inštalácia

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
playwright install chrome
```

## Spustenie

```bash
pytest -v
```

Testy sa spustia vo viditeľnom prehliadači Chrome a budú spomalené o 500 ms na akciu.