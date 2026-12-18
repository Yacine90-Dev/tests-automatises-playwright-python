from playwright.sync_api import Page

class BoutiquePage:
    def __init__(self, page: Page):
        self.page = page
        # Sélecteurs de la boutique et du panier
        self.tri_produits = page.locator("[data-test='product-sort-container']")
        self.badge_panier = page.locator("[data-test='shopping-cart-badge']")
        self.lien_panier = page.locator("[data-test='shopping-cart-link']")
        self.bouton_checkout = page.get_by_role("button", name="Checkout")
        self.sous_total = page.locator("[data-test='subtotal-label']")
        self.bouton_finish = page.get_by_role("button", name="Finish")
        self.message_confirmation = page.get_by_role("heading", name="Thank you for your order!")

    def trier_par_prix_croissant(self):
        self.tri_produits.select_option("lohi")

    def ajouter_produit(self, nom_technique: str):
        self.page.locator(f"[data-test='add-to-cart-{nom_technique}']").click()

    def aller_au_panier_et_commander(self):
        self.lien_panier.click()
        self.bouton_checkout.click()

    def remplir_livraison(self, prenom: str, nom: str, code_postal: str):
        self.page.get_by_placeholder("First Name").fill(prenom)
        self.page.get_by_placeholder("Last Name").fill(nom)
        self.page.get_by_placeholder("Zip/Postal Code").fill(code_postal)
        self.page.get_by_role("button", name="Continue").click()

    def finaliser_commande(self):
        self.bouton_finish.click()
