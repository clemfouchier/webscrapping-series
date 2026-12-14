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
from webscrapping_series.extractor import connect_url
from webscrapping_series.transform import clean_notes_allocine, clean_avis_allocine, clean_dates_allocine

def scraping_reviews_allocine(allocine_id: int, i=1) -> dict:
    """
    Récupération des notes, avis et dates de chaque review dans des listes.

    allocine_id : code unique par série que l'on retrouve dans l'URL.
    i : modifie la première page de récupération des commentaires, par défaut à 1
    headers : 
    """
    
    relative_url = 'https://www.allocine.fr/series/ficheserie-{allocine_id}/critiques/'

    # Initialisation variables
    allocine_id_list = []
    notesAllocine = []
    avisAllocine = []
    dateAllocine = []   

    while True:
        
        full_url = f"{relative_url}/?page={i}"

        response = connect_url(full_url)

        if not response:
            print("Pas de réponse du site")
            break
        
        # Quand la page n'existe pas, l'url revient au début
        if i > 1 and f"page={i}" not in response.url :
            print("Dernière page atteinte")
            break

        soup = bs(response.text, "html.parser")

        cartes = soup.select("div.review-card")

        if not cartes:
            print("Plus de critiques. Limite atteinte.")
            break

        # Enregistrer le 'allocine_id' pour chaque review
        for carte in cartes :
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
        "notes" : clean_notes_allocine(notesAllocine),
        "avis" : clean_avis_allocine(avisAllocine),
        "date" : clean_avis_allocine(dateAllocine)
    }

def scraping_info_series_allocine(allocine_code : int) -> dict:
    '''Renvoie les informations de la série sur Allocine sous forme de dict.
       Utiliser le code allociné dans l'URL de la série.
       Return None
    '''

    # Connexion URL
    url = f'https://www.allocine.fr/series/ficheserie_gen_cserie={allocine_code}.html'
    response = connect_url(url)

    if not response:
        print("Pas de réponse du site")
        return None

    # Création soup
    soup = bs(response.text,'html.parser')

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