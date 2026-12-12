# doc : https://towardsdatascience.com/from-jupyter-notebook-to-sc-582978d3c0c/
# doc : https://towardsdatascience.com/modularise-your-notebook-into-scripts-5d5ccaf3f4f3/
# doc : https://www.thoughtworks.com/en-sg/insights/blog/coding-habits-data-scientists

"""
Scraping de séries sur Allociné.

ENTREE
Prend comme valeur d'entrée l'ID Allociné de la série, soit le code unique par série qui se trouve dans l'URL.

SORTIE
- Un fichier "data_allocine.csv" avec les commentaires, les notes, la date etc.
- Un fichier "info_series.csv" avec les informations sur les séries
"""
# Import des librairies
import numpy as np, pandas as pd, requests, re, os
from bs4 import BeautifulSoup as bs
import time

def scraping_reviews_allocine(allocine_id: int, i=1, headers, proxies) -> dict:
    """
    Récupération des notes, avis et dates de chaque review dans des listes.

    allocine_id : code unique par série que l'on retrouve dans l'URL.
    i : modifie la première page de récupération des commentaires, par défaut à 1
    headers : 
    """
    
    relative_url = 'https://www.allocine.fr/series/ficheserie-{allocine_id}/critiques/'

    # Initialisation variables
    allocine_id_list = []
    card_id = 0     # pour la création du review_id.
    review_id_list = []
    notesAllocine = []
    avisAllocine = []
    dateAllocine = []   

    while True:
        full_url = f"{relative_url}/?page={i}"
        response = requests.get(full_url, headers=headers, proxies=proxies)

        try:
            response.raise_for_status()
        except Exception as exc:
            print(f'Problème dans la requette web : {exc}')
            break

        # Connexion
        page = requests.get(url=relative_url, headers=HEADERS, proxies=PROXIES)

        # Quand la page n'existe pas, l'url revient au début
        if i > 1 and f"page={i}" not in response.url :
            print("Dernière page atteinte")
            break

        soup = bs(response.text, "html.parser")

        cartes = soup.select("div.review-card")

        if not cartes:
            print("Plus de critiques. Limite atteinte.")
            break

        # Numéro unique pour chaque review qui commence par le allocine_id
        for c in cartes :
            card_id += 1
            review_id_list.append(allocine_id.astype(str) + card_id.astype(str))
            # Un numéro allocine_id par ligne
            allocine_id_list.append(allocine_id)

        # Récupération des informations
        noteSoup = soup.select("span.stareval-note")
        avisSoup = soup.select("div.content-txt.review-card-content")
        dateSoup = soup.select("span.review-card-meta-date.light")

        # Remplissage des listes
        [notesAllocine.append(notes.getText(strip=True)) for notes in noteSoup]
        [avisAllocine.append(avis.getText(strip=True)) for avis in avisSoup]
        [dateAllocine.append(date.getText(strip=True)) for date in dateSoup]

        print(f"Page {i} : {len(avisSoup)} critiques récupérées.")

        i += 1 # Page suivante
        time.sleep(2)

    return {
        "allocine_id" : allocine_id_list,
        "review_id" : review_id_list,
        "notes" : notesAllocine,
        "avis" : avisAllocine,
        "date" : dateAllocine
    }

def scraping_info_series_allocine(allocine_code : int) -> dict:
    '''Renvoie les informations de la série sur Allocine sous forme de dict.
       Utiliser le code allociné dans l'URL de la série.
       Return None
    '''

    url = f'https://www.allocine.fr/series/ficheserie_gen_cserie={allocine_code}.html'
    page = requests.get(url, headers=HEADERS, proxies=PROXIES)

    try:
      page.raise_for_status()
    except Exception as exc:
      print(f'Problème pour le code {allocine_code} : {exc}')
      return None

    # Création soup
    soup = bs(page.text,'html.parser')

    # Récupération titre
    title_tag = soup.select_one("div.titlebar-title.titlebar-title-xl")

    # Récupération affiche
    meta_image = soup.select_one('meta[property="og:image"]')
    image_url = meta_image["content"] if meta_image else None

    def extract_text(selector : str):
       '''Extrait et joint les textes d'un sélecteur CSS'''
       return "|".join(el.getText(strip=True) for el in soup.select(selector))
   
    return {
       'allocine_id' : allocine_code,
       'title' : title_tag.getText(strip=True) if title_tag else None,
       'genres' : extract_text("div.meta-body-info span.dark-grey-link"),
       'directors' : extract_text("div.meta-body-direction a.dark-grey-link"),
       'actors' : extract_text("div.meta-body-actor span.dark-grey-link"),
       'nationalities' : extract_text("div.meta-body-nationality span.dark-grey-link"),
       'affiche' : image_url
    }