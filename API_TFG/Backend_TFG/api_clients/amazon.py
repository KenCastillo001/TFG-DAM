# comparador/api_clients/amazon.py
import requests

def parse_price(price_str):
    try:
        return float(price_str.replace('$', '').replace(',', '').strip())
    except:
        return None

def fetch_amazon(query):
    url = "https://real-time-amazon-data.p.rapidapi.com/search"
    headers = {
        "X-RapidAPI-Key": "03ed58282dmsh16c843a2580cf81p11a93ejsnc57cae8a45c6",  # pon tu clave real aquí
        "X-RapidAPI-Host": "real-time-amazon-data.p.rapidapi.com"
    }
    params = {"query": query, "country": "US", "page": "1"}

    try:
        response = requests.get(url, headers=headers, params=params)
        data = response.json()
        results = []

        for item in data.get("data", {}).get("products", []):
            results.append({
                "source": "Amazon",
                "name": item.get("product_title"),
                "price": parse_price(item.get("product_price")),
                "vendor": item.get("product_byline"),
                "image": item.get("product_photo"),
                "url": item.get("product_url"),
            })
        return results

    except Exception as e:
        print(f"Error Amazon: {e}")
        return []
