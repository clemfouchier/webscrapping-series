import pandas as pd
import os
from webscrapping_series.scraper import scraping_reviews_allocine, scraping_info_series_allocine
from webscrapping_series.config import OUTPUT_FILE_SCRAPING, OUTPUT_FILE_INFO_SERIES


def main() :

    # Récupérer les données des reviews
    df_reviews_knight = pd.DataFrame(scraping_reviews_allocine(allocine_id=28230))
    print(df_reviews_knight)
    print("Nombre de reviews de la série 'A Knight of the Seven Kingdoms' scrappées : "\
          , len(df_reviews_knight), "enregistrées dans ", {OUTPUT_FILE_SCRAPING})
    print("Nombre de reviews duppliquées : ", df_reviews_knight["avis"].duplicated().sum())

    # Sauvegarder les données des reviews
    output_path = '../tests/{OUTPUT_FILE_SCRAPING}'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df_reviews_knight.to_csv(output_path, index=False, encoding="utf-8")

    # Récupérer les données des reviews
    df_info_knight = pd.DataFrame(scraping_info_series_allocine(allocine_id=28230))
    print("Informations de la série 'A Knight of the Seven Kingdoms' scrappées, \
          enregistrées dans ", {OUTPUT_FILE_INFO_SERIES})

    # Sauvegarder les informations
    output_path = '../tests/{OUTPUT_FILE_INFO_SERIES}'
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df_reviews_knight.to_csv(output_path, index=False, encoding="utf-8")

    print("Séries scappées !")

if __name__ == "__main__":
    
    main()

