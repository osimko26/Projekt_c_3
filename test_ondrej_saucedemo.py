# Ondrej Simko: Projekt číslo 3 - 3x automatizovaný test
# zvolená stránka je: https://www.saucedemo.com/

import re

import pytest
from playwright.sync_api import Page, expect

URL = "https://www.saucedemo.com/"
HESLO = "secret_sauce"

# --- Nastavenie prehliadača: viditeľný prehliadač Chrome a každá akcia sa spomalí o 500 ms
@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "headless": False,      # zviditeľnenie prehliadača
        "channel": "chrome",    # prehliadač chrome
        "slow_mo": 500,         # spomalenie na pol sekundu
    }


# --- Pomocná funkcia: na otvorenie stránky a prihlásenie zadaného používateľa
def prihlas(page: Page, meno: str, heslo: str = HESLO):
    page.goto(URL)
    page.locator("#user-name").fill(meno)
    page.locator("#password").fill(heslo)
    page.locator("#login-button").click()


# --- Testy ------------------------------------------------------------------
# Test číslo 1: úspešné prihlásenie používateľa a tento uvidí zoznam produktov (6)
def test_uspesne_prihlasenie(page: Page):
    prihlas(page, "standard_user")

    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(page.locator(".title")).to_have_text("Products")
    expect(page.locator(".inventory_item")).to_have_count(6)

# Test číslo 2: zablokovaný používateľ sa neprihlási a zobrazí sa mu chybová hláška
def test_zablokovany_pouzivatel(page: Page):
    prihlas(page, "locked_out_user")

    expect(page).to_have_url(URL)
    expect(page.locator('[data-test="error"]')).to_contain_text("Sorry, this user has been locked out.")

# Test číslo 3: kompletný happy scenár nákupu,  prihlásenie -> pridanie 2 produktov -> košík -> checkout -> potvrdenie
def test_kompletny_nakup(page: Page):
    prihlas(page, "standard_user")

    # 1. Pridám dva produkty do košíka
    page.locator('[data-test="add-to-cart-sauce-labs-backpack"]').click()
    page.locator('[data-test="add-to-cart-sauce-labs-bike-light"]').click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("2")

    # 2. Otvorím košík
    page.locator(".shopping_cart_link").click()
    expect(page.locator(".cart_item")).to_have_count(2)

    # 3. Vyplním svoje osobné údaje
    page.locator("#checkout").click()
    page.locator("#first-name").fill("Ondrej")
    page.locator("#last-name").fill("Simko")
    page.locator("#postal-code").fill("82101")
    page.locator("#continue").click()

    # 4. Skontrolujem, že súčet cien produktov sedí s "Item total"
    ceny = page.locator(".inventory_item_price").all_inner_texts()
    sucet = sum(float(cena.replace("$", "")) for cena in ceny)
    item_total = page.locator(".summary_subtotal_label").inner_text()
    assert item_total == f"Item total: ${sucet:.2f}"

    # 5. Dokončím objednávku
    page.locator("#finish").click()
    expect(page.locator(".complete-header")).to_have_text("Thank you for your order!")

# Test bonus: zoradenie cien od najnižšej po najvyšiu 'Price (low to high)'
def test_zoradenie_podla_ceny(page: Page):
    prihlas(page, "standard_user")

    # 1. Vyberiem zoradenie od najlacnejšej
    page.locator('[data-test="product-sort-container"]').select_option("lohi")

    # 2. Načítam všetky ceny a prevediem ich na čísla
    ceny_text = page.locator(".inventory_item_price").all_inner_texts()
    ceny = [float(cena.replace("$", "")) for cena in ceny_text]

    # 3. Skontrolujem, že ceny sú zoradené vzostupne
    assert ceny == sorted(ceny)
    assert ceny[0] == 7.99