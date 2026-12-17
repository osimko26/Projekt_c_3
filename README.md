# Projekt číslo 3: automatizované testy – stránka: SauceDemo

Štyri automatizované testy web stránky [saucedemo.com](https://www.saucedemo.com/) v Pythone pomocou **Playwright** a **pytest-playwright**.
Prihlasovanie aj testy sú v jednom súbore `test_ondrej_saucedemo.py`.

## Testy

- `test_uspesne_prihlasenie` – platný používateľ sa prihlási a vidí 6 produktov
- `test_zablokovany_pouzivatel` – zablokovaný používateľ sa neprihlási a zobrazí sa chybová hláška
- `test_kompletny_nakup` – nákup dvoch produktov vrátane kontroly súčtu cien a potvrdenia objednávky
- `test_zoradenie_podla_ceny` – zoradenie cien od najnižšej po najvyššiu 'Price (low to high)'

## Inštalácia

```bash
python -m venv .venv
# Windows:  .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
playwright install chromium
```

Vo Windows PowerShelli sa prostredie aktivuje príkazom `.venv\Scripts\Activate.ps1`. Ak PowerShell hlási, že spúšťanie skriptov je zakázané, stačí raz spustiť:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Spustenie

```bash
pytest -v
```

Testy sa štandardne spustia bez okna prehliadača (v Chromiu), takže fungujú aj v prostredí bez grafického rozhrania, napr. v CI.

Viditeľné a spomalené spustenie (o 500 ms na akciu) na ladenie:

```bash
pytest -v --headed --slowmo 500
```

Spustenie v nainštalovanom prehliadači Google Chrome:

```bash
pytest -v --browser-channel chrome
```
