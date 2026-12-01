import os

import requests
#Importamos la funcion load_dotenv de la libreria dotenv, 
# que nos permite cargar variables de entorno en el archivo ".env"
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("REST_COUNTRIES_API_KEY")

def get_country(country):
    #URL original: 'https://api.restcountries.com/countries/v5?q=canada'
    url = f"https://api.restcountries.com/countries/v5"

    #Remplazamos los parametros por defecto con: "params" y cambiamos "?q=canada" por "q"
    params = {
        "q": country
    }

    #La llave de demo devuelve informacion de muestra mas un bloque de aviso data._demo;
    # nunca toca tu cuenta o el limite de usos.
    headers = {
        "Authorization": f"Bearer {API_KEY}"
    }

    response = requests.get(
        url,
        params = params,
        headers = headers
    )

    response.raise_for_status()

    return response.json()