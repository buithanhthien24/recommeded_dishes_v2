import requests
import json

url = "http://127.0.0.1:5001/recommend"

payload = {
    "current_date": "2026-12-21",
    "inventory_items": [
        {"ingredient_id": 1, "quantity": 500, "expiration_date": "2026-12-22"}, # Sắp hết hạn (còn 1 ngày)
        {"ingredient_id": 2, "quantity": 300, "expiration_date": "2026-12-30"},
        {"ingredient_id": 3, "quantity": 4, "expiration_date": "2026-12-28"}
    ],
    "family_profiles": [
        {
            "allergies": [99],  # Ví dụ: dị ứng hải sản (ID 99)
            "health_goals": ["High-Protein", "Low-Carb"],
            "preferred_tags": ["it_dau", "nhanh_gon"]
        },
        {
            "allergies": [],
            "health_goals": ["High-Protein", "Eat-Clean"],
            "preferred_tags": ["thanh_dam"]
        }
    ],
    "all_recipes": [
        {
            "id": 101,
            "name": "Gà áp chảo rau củ",
            "categories": ["High-Protein", "Low-Carb", "Eat-Clean", "it_dau"],
            "ingredients": [
                {"ingredient_id": 1, "is_main_ingredient": True},
                {"ingredient_id": 2, "is_main_ingredient": False}
            ]
        },
        {
            "id": 102,
            "name": "Tôm sốt bơ tỏi",
            "categories": ["High-Protein", "Low-Carb"],
            "ingredients": [
                {"ingredient_id": 99, "is_main_ingredient": True},
                {"ingredient_id": 2, "is_main_ingredient": False}
            ]
        },
        {
            "id": 103,
            "name": "Bò bít tết khoai tây",
            "categories": ["High-Protein"],
            "ingredients": [
                {"ingredient_id": 50, "is_main_ingredient": True},
                {"ingredient_id": 3, "is_main_ingredient": False}
            ]
        },
        {
            "id": 104,
            "name": "Trứng cuộn rau củ",
            "categories": ["High-Protein", "nhanh_gon"],
            "ingredients": [
                {"ingredient_id": 3, "is_main_ingredient": True},
                {"ingredient_id": 2, "is_main_ingredient": False}
            ]
        }
    ]
}

response = requests.post(url, json=payload)
print(json.dumps(response.json(), indent=2, ensure_ascii=False))