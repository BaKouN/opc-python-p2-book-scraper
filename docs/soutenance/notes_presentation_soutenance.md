# Notes de Presentation - Books to Scrape
## Duree totale : 15 minutes (10-20 min acceptable)

---

## Slide 1 - Titre (30 sec)

"Bonjour, je suis Haroun Bakhouche et je vais vous presenter mon projet de web scraping Python : Books to Scrape."

"L'objectif : creer un pipeline ETL complet pour extraire automatiquement les donnees d'un site e-commerce de livres."

---

## Slide 2 - Contexte du Projet (1 min)

**Points cles a mentionner :**
- Books to Scrape est un site d'entrainement au scraping
- 1000 livres repartis en 50 categories
- Systeme de pagination (plusieurs pages par categorie)
- Structure HTML coherente et previsible

"J'ai choisi ce site car il represente un cas realiste de site e-commerce avec une complexite suffisante : pagination, categories multiples, et donnees riches par produit."

---

## Slide 3 - Objectif Principal (1 min)

**Points cles a mentionner :**
- Automatisation complete sans intervention manuelle
- Extraction de toutes les donnees produits
- Export structure en CSV
- Telechargement des images de couverture

"L'objectif etait de creer un outil capable de scraper l'integralite du site de maniere autonome, en gerant automatiquement la navigation entre pages et categories."

---

## Slide 4 - Architecture Modulaire (2 min) ⭐ IMPORTANT

**Points cles a mentionner :**
- 3 scripts Python qui s'appellent entre eux
- Approche progressive : du plus simple au plus complexe

**Script 1 : single_book_scrapper.py**
- Fonctions de base pour extraire les donnees d'UN livre
- Sert de fondation pour les autres scripts

**Script 2 : category_list_scrapper.py**
- Importe et reutilise les fonctions du script 1
- Ajoute la gestion de la pagination (bouton "next")
- Parcourt toutes les pages d'une categorie

**Script 3 : entire_book_site_scrapper.py**
- Importe le script 2
- Orchestre le scraping des 50 categories
- Point d'entree principal

"Cette architecture modulaire evite la duplication de code et facilite la maintenance. Si je dois modifier l'extraction d'un champ, je le fais une seule fois dans single_book_scrapper.py."

---

## Slide 5 - Pipeline ETL en Detail (2 min 30) ⭐ IMPORTANT

### Extract (Extraction)
- Librairie `requests` pour les requetes HTTP
- Timeout de 10 secondes pour eviter les blocages
- `response.encoding = 'utf-8'` pour le symbole £
- Boucle while pour la pagination automatique

### Transform (Transformation)
- `BeautifulSoup` pour parser le HTML
- Navigation dans le DOM avec `find()` et `find_all()`
- Extraction de 10 champs structures
- Gestion des cas particuliers (livres sans description)

### Load (Chargement)
- Export en CSV avec `csv.DictWriter`
- Un fichier par categorie avec horodatage
- Images telechargees dans un sous-dossier
- Nommage unique : titre_upc.jpg

"Ce pipeline ETL permet de transformer des pages HTML brutes en donnees structurees exploitables pour des analyses futures."

---

## Slide 6 - Donnees Extraites (1 min)

**Les 10 champs extraits :**
1. URL du livre
2. Code UPC (identifiant unique)
3. Titre complet
4. Prix TTC et HT
5. Disponibilite en stock
6. Description produit
7. Categorie thematique
8. Note utilisateur (1-5 etoiles)
9. URL image couverture
10. Nombre de reviews

"J'ai identifie ces champs en analysant la page produit avec l'inspecteur du navigateur. Chaque champ correspond a un element HTML specifique."

**Si on vous demande comment vous avez identifie les champs :**
"J'ai utilise les DevTools du navigateur (F12) pour inspecter la structure HTML. Par exemple, le prix est dans une balise `<th>` avec le texte 'Price', la note est dans une classe CSS 'star-rating'."

---

## Slide 7 - Demonstration Live (3 min) ⭐ DEMO

**Commandes a executer :**
```bash
cd /Users/harounb/Documents/OpenClassroom/P2
source env/bin/activate
python category_list_scrapper.py
```

**Pendant la demo, montrer :**
1. L'activation de l'environnement virtuel
2. Le lancement du script (choisir une petite categorie)
3. Les logs en temps reel dans le terminal
4. Le fichier CSV genere dans output/
5. Le dossier images/ avec les couvertures

**Si la demo prend trop de temps :**
"Le scraping complet du site prend environ 15 minutes pour les 1000 livres. Je vais vous montrer les resultats pre-generes."

Ouvrir le dossier output/ et montrer :
- Un fichier CSV (l'ouvrir dans un tableur ou VS Code)
- Le dossier images/

---

## Slide 8 - Gestion Robuste des Erreurs (1 min 30)

**4 mecanismes de robustesse :**

1. **Gestion des timeouts**
   - Timeout de 10 secondes sur chaque requete
   - Evite les blocages si le serveur ne repond pas

2. **Livres sans description**
   - Certains livres n'ont pas de description
   - Le code detecte ce cas et met "N/A"

3. **Encodage UTF-8**
   - Force l'encodage pour le symbole £
   - Sans ca, le prix s'affiche mal dans le CSV

4. **Logging detaille**
   - Affichage de la progression en temps reel
   - Facilite le debogage si erreur

"En cas d'erreur sur un livre, le scraping continue avec les autres. Le livre en erreur est enregistre avec un marqueur SCRAPING_ERROR."

---

## Slide 9 - Bonnes Pratiques (1 min)

**Environnement virtuel :**
- `python -m venv env` pour isoler les dependances
- Garantit la reproductibilite sur d'autres machines
- requirements.txt avec seulement 2 dependances

**Fichier .gitignore :**
- Exclut `/env` (environnement virtuel)
- Exclut `/output` (donnees generees)
- Exclut `__pycache__/` (fichiers compiles)

"Le repository GitHub contient uniquement le code source. Les donnees extraites et l'environnement virtuel ne sont pas versionnes, conformement aux bonnes pratiques."

---

## Slide 10 - Ameliorations Futures (1 min)

**4 pistes d'amelioration :**

1. **Parallelisation** - asyncio/aiohttp pour scraper plusieurs categories simultanement (actuellement ~15 min pour 1000 livres)

2. **Base de donnees** - SQLite ou PostgreSQL au lieu de CSV pour des requetes complexes

3. **Scheduling** - Cron ou APScheduler pour executer le scraper periodiquement

4. **API REST** - FastAPI pour exposer les donnees via une API web

"Ces ameliorations permettraient de passer d'un script ponctuel a une solution de production."

---

## Slide 11 - Questions (jusqu'a la fin)

"Merci pour votre attention. Je suis pret a repondre a vos questions."

---

# QUESTIONS FREQUENTES A PREPARER

## Q: Comment avez-vous identifie les champs de donnees ?
"J'ai utilise l'inspecteur du navigateur (F12) pour analyser la structure HTML de la page produit. Par exemple, les informations produit sont dans un tableau HTML, chaque ligne ayant un `<th>` pour le libelle et un `<td>` pour la valeur."

## Q: Comment vous assurez-vous que l'env virtuel n'est pas dans le repo ?
"J'ai ajoute `/env` dans le fichier .gitignore. On peut verifier avec `git status` que le dossier env/ apparait comme 'untracked' ou n'apparait pas du tout."

## Q: Comment les donnees extraites sont exclues du repo ?
"Le dossier `/output` est egalement dans le .gitignore. Les donnees sont livrees separement dans un fichier ZIP."

## Q: Expliquez le pipeline ETL de votre programme ?
"Extract : requests recupere le HTML, Transform : BeautifulSoup parse et extrait les 10 champs, Load : csv.DictWriter exporte en CSV et requests telecharge les images."

## Q: Pourquoi 3 scripts separes ?
"Pour la modularite et eviter la duplication. single_book contient la logique d'extraction, category_list ajoute la pagination, entire_site orchestre les 50 categories. Chaque script importe le precedent."

## Q: Comment gerez-vous la pagination ?
"Une boucle while cherche le bouton 'next'. Tant qu'il existe, le script extrait l'URL de la page suivante et continue. Quand il n'y a plus de bouton next, la boucle s'arrete."

## Q: Que se passe-t-il si le site est indisponible ?
"Le timeout de 10 secondes evite un blocage infini. Si une requete echoue, le try/except capture l'erreur et le scraping continue avec les autres livres."

---

# TIMING RESUME

| Slide | Duree | Cumul |
|-------|-------|-------|
| 1. Titre | 0:30 | 0:30 |
| 2. Contexte | 1:00 | 1:30 |
| 3. Objectif | 1:00 | 2:30 |
| 4. Architecture | 2:00 | 4:30 |
| 5. Pipeline ETL | 2:30 | 7:00 |
| 6. Donnees | 1:00 | 8:00 |
| 7. Demo | 3:00 | 11:00 |
| 8. Erreurs | 1:30 | 12:30 |
| 9. Bonnes pratiques | 1:00 | 13:30 |
| 10. Ameliorations | 1:00 | 14:30 |
| 11. Questions | 0:30 | 15:00 |

**Total presentation : ~15 minutes**
**Discussion avec evaluateur : 10 minutes**
**Debrief : 5 minutes**
