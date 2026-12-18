from playwright.sync_api import Page, expect
from pages.login_page import LoginPage

def test_connexion_reussie(page: Page):
    login_page = LoginPage(page)
    login_page.ouvrir()
    login_page.se_connecter("standard_user", "secret_sauce")
    
    expect(page.get_by_text("Products")).to_be_visible()

def test_connexion_echouee_mauvais_mot_de_passe(page: Page):
    login_page = LoginPage(page)
    login_page.ouvrir()
    login_page.se_connecter("standard_user", "mauvais_mdp_123")
    
    expect(login_page.message_erreur).to_be_visible()
