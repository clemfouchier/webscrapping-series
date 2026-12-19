import pandas as pd
import re

def clean_notes_allocine(notes:list) -> list: 
    notes = [note.replace(",", ".") for note in notes]
    notes = [note.astype(int) for note in notes]
    return notes

def clean_avis_allocine(avis:list) -> list:
    avis = [re.sub(r'[\x00-\x1f\x7f\xa0\uf000-\uffff]', ' ', a) for a in avis]
    return avis

def clean_dates_allocine(dates:list) -> list:
    # Supprimer le "Publié le" avant chaque date.
    dates = [date.replace("Publiée le ", "") for date in dates]

    # Traduire le mois du Français à l'anglais pour convertir en format date.
    mois = {
    'janvier': 'January', 'février': 'February', 'mars': 'March',
    'avril': 'April', 'mai': 'May', 'juin': 'June',
    'juillet': 'July', 'août': 'August', 'septembre': 'September',
    'octobre': 'October', 'novembre': 'November', 'décembre': 'December'
    }
    dates = [date.replace(mois, regex=True) for date in dates]
    return dates