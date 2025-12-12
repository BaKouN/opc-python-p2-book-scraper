# Books to Scrape - Web Scraper

Scraper Python pour extraire les donnees du site [Books to Scrape](http://books.toscrape.com/).

## Installation

```bash
python -m venv env
source env/bin/activate
pip install -r requirements.txt
```

## Utilisation

```bash
# Scraper un seul livre
python single_book_scrapper.py [URL]

# Scraper une categorie
python category_list_scrapper.py [URL]

# Scraper tout le site
python entire_book_site_scrapper.py
```

Exemples :
```bash
python single_book_scrapper.py "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"
python category_list_scrapper.py "https://books.toscrape.com/catalogue/category/books/travel_2/index.html"
```

## Fichiers de sortie

Les donnees sont exportees dans le dossier `output/` :

| Script | CSV | Images |
|--------|-----|--------|
| single_book_scrapper | `{upc}_{date}.csv` | - |
| category_list_scrapper | `{categorie}_list_{date}.csv` | `images/{title}_{upc}.jpg` |
| entire_book_site_scrapper | Un CSV par categorie | `images/{title}_{upc}.jpg` |

## Donnees extraites

- URL du produit
- UPC
- Titre
- Prix (TTC et HT)
- Disponibilite
- Description
- Categorie
- Note
- URL de l'image

## FAQ

**Q: Le scraping echoue sur certains livres ?**

Certains livres n'ont pas de description. Le scraper gere ce cas et continue. Si une erreur inconnue se produit, le livre est enregistre avec l'URL defaillante, `upc=SCRAPING_ERROR` et le message d'erreur dans le titre.

**Q: Pourquoi le dossier output/ ?**

Bonne pratique : separer le code des donnees generees. Le dossier est cree automatiquement et ignore par git.

**Q: Comment trouver l'URL d'une categorie ?**

Sur books.toscrape.com, cliquez sur une categorie dans le menu de gauche. L'URL ressemble a :
`https://books.toscrape.com/catalogue/category/books/mystery_3/index.html`
