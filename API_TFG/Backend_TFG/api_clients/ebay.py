# comparador/api_clients/ebay.py
# comparador/api_clients/ebay.py
import requests

def parse_price(price_str):
    try:
        # Elimina símbolos de moneda y convierte a float
        return float(price_str.replace('US', '').replace('C', '').replace('$', '').replace(',', '').strip())
    except:
        return None

def fetch_ebay(query):
    url = "https://ebay-data-scraper.p.rapidapi.com/products/search"
    headers = {
        "X-RapidAPI-Key": "03ed58282dmsh16c843a2580cf81p11a93ejsnc57cae8a45c6",
        "X-RapidAPI-Host": "ebay-data-scraper.p.rapidapi.com"
    }
    params = {"query": query, "country": "US"}

    try:
        response = requests.get(url, headers=headers, params=params)
        data = response.json()

        results = []
        for item in data.get("data", []):
            results.append({
                "source": "eBay",
                "name": item.get("name"),
                "price": parse_price(item.get("price", "")),
                "image": item.get("thumbnail"),
                "url": item.get("link"),
                "vendor": item.get("product_location", "Unknown")
            })
        return results

    except Exception as e:
        print("❌ Error eBay:", e)
        return []
