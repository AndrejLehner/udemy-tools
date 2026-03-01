import requests
import pandas as pd

cookies = {
    "csrftoken": "EeNa9VKdouWnPdKJJ0tBo2N5ZeeuEcSq",
    "access_token": "7FE7ePD0znybDZ5LQNl/LGsOIRbkBFvE0yXS9Zl8l3Y:nxwdziMXpNY8FddGFX+5ws1tzPgY/YTIhg5BvjQX+5k",
    "dj_session_id": "9fk8sqp6m51ndtlhvqh1tfqrdw2v63d2"
}

headers = {"X-Requested-With": "XMLHttpRequest"}

all_courses = []

for page in range(1, 51):  # 50 Seiten
    r = requests.get(
        f"https://www.udemy.com/api-2.0/purchase-history/purchase-history-data/?page_number={page}&data_type=courses",
        headers=headers,
        cookies=cookies
    )
    data = r.json()
    for order in data["results"]:
        for item in order["items"]:
            all_courses.append({
                "title": item["title"],
                "url": "https://www.udemy.com" + item["url"],
                "price": item["price_money_text"],
                "date": order["purchase_date_text"],
                "payment": order["payment_method"]
            })
    print(f"Seite {page}/50 fertig – {len(all_courses)} Kurse bisher")

df = pd.DataFrame(all_courses)
df.to_excel("udemy_purchases.xlsx", index=False)
print("Fertig!")