**De :** Haroun Bakhouche
**A :** Sam (Responsable d'equipe)
**Objet :** Application Web Scraper - Pipeline ETL Books to Scrape

---

Bonjour Sam,

Je vous presente l'application de web scraping developpee pour extraire les donnees du site Books to Scrape. Cette application implemente un **pipeline ETL complet** (Extract, Transform, Load) structure en trois modules Python.

## Phase Extract (Extraction)

L'extraction s'effectue via la librairie **requests** pour recuperer le contenu HTML des pages. Le scraper parcourt automatiquement toutes les pages grace a la detection du bouton "next" pour gerer la pagination. Un timeout de 10 secondes est configure pour eviter les blocages reseau.

## Phase Transform (Transformation)

La transformation utilise **BeautifulSoup** pour parser le DOM HTML et extraire 10 champs structures par livre :
- Informations produit : UPC, titre, prix (TTC/HT), disponibilite
- Metadonnees : categorie, note (etoiles), description
- Ressources : URL produit, URL image

Le code gere les cas particuliers (livres sans description) et les erreurs sont tracees avec un marqueur specifique pour ne pas interrompre le processus.

## Phase Load (Chargement)

Les donnees sont exportees en **fichiers CSV** (un par categorie) avec horodatage dans le nom. Les images de couverture sont telechargees dans un dossier separe avec un nommage unique (titre + UPC). Tout est stocke dans un repertoire `output/` distinct du code source.

## Architecture modulaire

L'application est structuree en 3 scripts qui s'appellent entre eux :
1. `single_book_scrapper.py` : fonctions de base pour un livre
2. `category_list_scrapper.py` : etend a une categorie avec pagination
3. `entire_book_site_scrapper.py` : orchestre les 50 categories

Cette architecture evite la duplication de code et facilite la maintenance.

Cordialement,
Haroun Bakhouche
