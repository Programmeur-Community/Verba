# Verba

Verba est une application de bureau gratuite et open source pour conjuguer les verbes français. Elle utilise une interface graphique construite avec CustomTkinter.

## Fonctionnalités

- Recherche d'un verbe français
- Affichage des conjugaisons dans cinq onglets :
  - Indicatif
  - Subjonctif
  - Conditionnel
  - Impératif
  - Participe
- Réinitialisation rapide avec la commande **Fichier > Nouveau**

## Prérequis

- Python 3.10 ou supérieur
- `pip`

## Installation

1. Cloner le projet :

```bash
git clone https://github.com/Programmeur-Community/Verba
```

```bash
cd Verba
```

2. Créez un environnement virtuel :

```bash
python -m venv venv
```

3. Activer l'environnement virtuel :
   - Sous Windows (PowerShell) :

     ```bash
     ./venv/Scripts/activate
     ```

   - Sous macOS/Linux :

     ```bash
     source .venv/bin/activate
     ```

4. Installez les dépendances :

```bash
pip install -r requirements.txt
```

## Lancement

Avec l'environnement virtuel activé, démarrez l'application :

```bash
python app.py
```

## Utilisation

1. Saisissez un verbe à l'infinitif dans le champ de recherche, par exemple `manger`.
2. Cliquez sur **Conjuguer** ou appuyez sur Entrée.
3. Consultez les temps disponibles dans les différents onglets.
4. Utilisez **Fichier > Nouveau** pour effacer la recherche et les résultats.

Si le verbe est mal orthographié ou inconnu, l'application affiche un avertissement.

## Structure du projet

```text
app.py                 - Point d'entrée et barre de menus
search_frame.py        - Champ de recherche et bouton Conjuguer
display_frame.py       - Onglets des différents modes
tab/base_tab_view.py   - Conjugaison et affichage des temps
toplevel/about_app.py  - Fenêtre À propos
themes/                - Thème graphique CustomTkinter
requirements.txt       - Dépendance principale
```

---

## Auteur

- [**Programmeur**](https://www.programmeur-community.com/)

  Pour tout contact ou besoin de collaboration, cliquez [ici](https://www.programmeur-community.com/contact).

### Rejoinez-nous

- Facebook : [ici](https://web.facebook.com/profile.php?id=61555138603557)
