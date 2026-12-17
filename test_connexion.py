from playwright.sync_api import Page, expect

# Scénario 1 : Cas passant (Bon identifiant + Bon mot de passe)
def test_connexion_reussie(page: Page):
    page.goto("https://saucedemo.com")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    
    # Vérification : on arrive bien sur la page des produits ("Products")
    expect(page.get_by_text("Products")).to_be_visible()

# Scénario 2 : Cas non passant (Mauvais mot de passe)
def test_connexion_echouee_mauvais_mot_de_passe(page: Page):
    page.goto("https://saucedemo.com")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("mauvais_mdp_123")
    page.get_by_role("button", name="Login").click()
    
    # Vérification : un message d'erreur rouge s'affiche bien à l'écran
    expect(page.locator("[data-test='error']")).to_be_visible()
# Scénario 3 : Simulation d'un bug pour voir la capture d'écran automatique
def test_connexion_avec_bug_simule(page: Page):
    page.goto("https://saucedemo.com")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name="Login").click()
    
    # Le robot cherche un titre impossible ("Bienvenue sur l'espace VIP") -> Échec volontaire !
    expect(page.get_by_text("Bienvenue sur l'espace VIP")).to_be_visible()
