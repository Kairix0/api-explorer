import requests
from countries_api import get_country

def main():
    print("🌎 API Explorer")

    country = input("Ingresa un pais: ")

    data = get_country(country)
#Navegar dentro del JSON entregado por la api "revision.json"
    #print(f"Informacion sobre: {data["data"]["objects"][0]["capitals"]}")

    #Mostramos las palabras clave del JSON para saber que categorias contiene
    country_data = data["data"]["objects"][0]
    
    for key in country_data:
        print(key)

    try:
        option = input("Seleccione categoria ")
        print(option)

        print(f"Informacion solicitada: {country_data[option]}")

    except Exception as e:
        print(f"error {e}, la categoria {option} no existe")

if __name__ == "__main__":
    main()