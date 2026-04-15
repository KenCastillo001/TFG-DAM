# metales/services.py
import requests

def obtener_precios_metales():
    url = "https://live-metal-prices.p.rapidapi.com/v1/latest/XAU,XAG,PA,PL,GBP,EUR/EUR"

    headers = {
        "x-rapidapi-key": "03ed58282dmsh16c843a2580cf81p11a93ejsnc57cae8a45c6",
        "x-rapidapi-host": "live-metal-prices.p.rapidapi.com"
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()
    else:
        return {"error": f"Error al obtener precios: {response.status_code}"}

