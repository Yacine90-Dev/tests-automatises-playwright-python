from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        # On range ici tous les sélecteurs de la page de connexion
        self.champ_utilisateur = page.get_by_placeholder("Username")
        self.champ_mot_de_passe = page.get_by_placeholder("Password")
        self.bouton_connexion = page.get_by_role("button", name="Login")
        self.message_erreur = page.locator("[data-test='error']")

    def ouvrir(self):
        self.page.goto("https://saucedemo.com")

    def se_connecter(self, utilisateur: str, mot_de_passe: str):
        self.champ_utilisateur.fill(utilisateur)
        self.champ_mot_de_passe.fill(mot_de_passe)
        self.bouton_connexion.click()
