import requests



def fetch_aliexpress(query):
    url = "https://aliexpress-datahub.p.rapidapi.com/item_search_3"
    headers = {
        "x-rapidapi-key": "03ed58282dmsh16c843a2580cf81p11a93ejsnc57cae8a45c6",
        "x-rapidapi-host": "aliexpress-datahub.p.rapidapi.com"
    }
    params = {
        "q": query,
        "page": "1",
        "region": "US"
    }

    try:
        response = requests.get(url, headers=headers, params=params)
        data = response.json()
        products = []

        for entry in data.get("result", {}).get("resultList", []):
            item = entry.get("item", {})
            price = item.get("sku", {}).get("def", {}).get("promotionPrice")

            if price is None:
                continue

            products.append({
                "source": "AliExpress",
                "name": item.get("title"),
                "price": float(price),
                "image": f"https:{item.get('image')}",
                "url": f"https:{item.get('itemUrl')}"
            })

        return products

    except Exception as e:
        print(f"Error al buscar en AliExpress: {e}")
        return []
