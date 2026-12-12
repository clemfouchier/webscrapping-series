import time
import requests
from config import HEADERS, PROXIES

def fetch_page(url:str):

    response = requests.get(url=url, headers=HEADERS, proxies=PROXIES)

    try:
        response.raise_for_status()
        time.sleep(1)
        return response.text
    
    except Exception as exc:   
        print(f'Problème dans la requette sur {url} : {exc}')
        return None

    # Création soup
    soup = bs(reponse.text,'html.parser')