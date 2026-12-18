# 🧪 Portfolio QA — Automatisation Python & Playwright

Suite de tests End-to-End (E2E) structurée avec le **Page Object Model (POM)**, **Pytest** et **Playwright**, selon les standards **ISTQB**.

## 🏗️ Architecture & Scénarios
* **`pages/` (Page Object Model) :** Séparation des sélecteurs (`LoginPage`, `BoutiquePage`) et des scénarios pour une maintenance facilitée.
* **`test_connexion.py` :** Scénarios passants et non passants sur l'authentification SauceDemo.
* **`test_panier_commande.py` :** Parcours E2E complet (tri par prix, ajout panier, vérification dynamique du badge et calcul du sous-total).
* **`test_wikipedia.py` :** Vérification fonctionnelle du moteur de recherche.

## 🚀 Exécution
1. `pip install -r requirements.txt`
2. `python -m playwright install`
3. `python -m pytest --html=rapport.html --self-contained-html --screenshot=only-on-failure`
 
## Badges & Rapport visuel 
![ISTQB](https://shields.io) ![Python](https://shields.io) ![Playwright](https://shields.io) 
 
![Rapport de tests Pytest](images/rapport_pytest.png) 
 
## Badges & Rapport visuel 
![ISTQB](https://shields.io) ![Python](https://shields.io) ![Playwright](https://shields.io) 
 
![Rapport de tests Pytest](images/rapport_pytest.png) 
