# 🧪 Portfolio Automatisation des Tests — Python & Playwright

Ce projet présente mes scripts d'automatisation de tests fonctionnels (End-to-End) réalisés avec **Python**, **Pytest** et **Playwright**, selon les bonnes pratiques **ISTQB**.

## 🎯 Scénarios couverts
* **Tests de recherche (`test_wikipedia.py`) :** Vérification du moteur de recherche et affichage des résultats attendus.
* **Tests d'authentification (`test_connexion.py`) :** Cas passants, cas non passants (gestion des erreurs) et capture d'écran automatique en cas d'anomalie sur SauceDemo.

## 🚀 Lancer les tests localement
1. Installer les dépendances : `pip install -r requirements.txt`
2. Installer les navigateurs : `python -m playwright install`
3. Exécuter les tests avec rapport HTML : `python -m pytest --html=rapport.html --self-contained-html --screenshot=only-on-failure`
