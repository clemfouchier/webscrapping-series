# https://share.google/aimode/T9XDceyyb6RWWy0De

# Pour scrapping
BASE_URL = 'https://www.allocine.fr/series/'
HEADERS = {'User-Agent': 'Mozilla/5.0'}
PROXIES = {"http" : "http://45.194.3.108:8080"}

# Noms fichiers
OUTPUT_FILE_SCRAPING = "data_allocine"
OUTPUT_FILE_CLEAN = "data_clean.csv"
OUTPUT_FILE_PREPROCESSED = "data_preprocessed.csv"
OUTPUT_FILE_INFO_SERIES = "info_series.csv"