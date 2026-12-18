from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.boutique_page import BoutiquePage

def test_parcours_achat_complet(page: Page):
    login_page = LoginPage(page)
    boutique_page = BoutiquePage(page)

    # 1. Connexion
    login_page.ouvrir()
    login_page.se_connecter("standard_user", "secret_sauce")

    # 2. Tri et ajout au panier
    boutique_page.trier_par_prix_croissant()
    boutique_page.ajouter_produit("sauce-labs-onesie")
    boutique_page.ajouter_produit("sauce-labs-bike-light")
    expect(boutique_page.badge_panier).to_have_text("2")

    # 3. Commande et vérification du total
    boutique_page.aller_au_panier_et_commander()
    boutique_page.remplir_livraison("Yacin", "Testeur", "00225")
    expect(boutique_page.sous_total).to_contain_text("17.98")

    # 4. Confirmation
    boutique_page.finaliser_commande()
    expect(boutique_page.message_confirmation).to_be_visible()
