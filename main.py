from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*", "methods": ["GET", "POST", "OPTIONS"]}})

# Trọng số kết hợp giữa AI (Similarity) và Logic nghiệp vụ (Tủ lạnh)
WEIGHT_AI_SIMILARITY = 100.0   # Trọng số cho điểm tương đồng AI (0 -> 1)
WEIGHT_EXPIRING_BONUS = 0.4    # Thưởng theo tỷ lệ đồ sắp hết hạn
WEIGHT_MISSING_MAIN = -5.0     # Phạt nếu thiếu nguyên liệu chính

def days_between(d1_str, d2_str):
    try:
        if not d1_str or not d2_str:
            return 999
        d1 = datetime.strptime(d1_str, "%Y-%m-%d")
        d2 = datetime.strptime(d2_str, "%Y-%m-%d")
        return (d2 - d1).days
    except Exception:
        return 999

@app.route('/recommend', methods=['POST'])
def recommend_recipes():
    try:
        data = request.json
        current_date_str = data.get('current_date', datetime.now().strftime('%Y-%m-%d'))
        family_profiles = data.get('family_profiles', [])
        all_recipes = data.get('all_recipes', [])
        
        # Map Inventory
        inventory_map = {
            item.get('ingredient_id'): {
                'quantity': item.get('quantity', 0),
                'expiration_date': item.get('expiration_date')
            }
            for item in data.get('inventory_items', [])
        }

        # 1. Tổng hợp Dị ứng & Profile văn bản cho AI
        family_allergy_ids = set()
        family_tokens = []
        for profile in family_profiles:
            family_allergy_ids.update(profile.get('allergies', []))
            family_tokens.extend(profile.get('health_goals', []))
            family_tokens.extend(profile.get('preferred_tags', [])) # VD: ['cay', 'it_dau']

        # 2. LỌC CỨNG (Hard Filter): Loại bỏ dị ứng trước khi đưa vào AI
        safe_recipes = []
        for recipe in all_recipes:
            recipe_ing_ids = {ri['ingredient_id'] for ri in recipe.get('ingredients', [])}
            if recipe_ing_ids.isdisjoint(family_allergy_ids):
                safe_recipes.append(recipe)

        if not safe_recipes:
            return jsonify({'status': 'success', 'total_analyzed': len(all_recipes), 'recommendations': []})

        # 3. VECTOR HÓA BẰNG TF-IDF (Content-Based Filtering)
        recipe_docs = []
        for r in safe_recipes:
            # Kết hợp categories + id nguyên liệu thành chuỗi đặc trưng
            cats = " ".join(r.get('categories', []))
            ings = " ".join([f"ing_{ri['ingredient_id']}" for ri in r.get('ingredients', [])])
            recipe_docs.append(f"{cats} {ings}")

        # Profile gia đình = mục tiêu sức khỏe + các nguyên liệu đang có trong tủ lạnh (để AI hiểu sự tương đồng)
        inv_tokens = [f"ing_{inv_id}" for inv_id in inventory_map.keys()]
        family_doc = " ".join(family_tokens + inv_tokens)

        vectorizer = TfidfVectorizer()
        # Fit trên toàn bộ công thức + hồ sơ gia đình
        tfidf_matrix = vectorizer.fit_transform(recipe_docs + [family_doc])
        
        recipe_vectors = tfidf_matrix[:-1]
        family_vector = tfidf_matrix[-1]

        # Tính Cosine Similarity giữa gia đình và từng món ăn (kết quả mảng 0 -> 1)
        ai_sim_scores = cosine_similarity(family_vector, recipe_vectors).flatten()

        # 4. KẾT HỢP ĐIỂM AI VỚI RÀNG BUỘC TỦ LẠNH
        scored_recipes = []
        for idx, recipe in enumerate(safe_recipes):
            ai_score = float(ai_sim_scores[idx]) * WEIGHT_AI_SIMILARITY
            expiring_bonus = 0.0
            missing_main = False

            for ri in recipe.get('ingredients', []):
                ing_id = ri['ingredient_id']
                if ing_id in inventory_map:
                    exp_date = inventory_map[ing_id]['expiration_date']
                    if exp_date and 0 <= days_between(current_date_str, exp_date) <= 3:
                        expiring_bonus += WEIGHT_EXPIRING_BONUS * WEIGHT_AI_SIMILARITY
                elif ri.get('is_main_ingredient', False):
                    missing_main = True

            final_score = ai_score + expiring_bonus
            if missing_main:
                final_score += (WEIGHT_MISSING_MAIN * 10)

            scored_recipes.append({
                'recipe_id': recipe.get('id'),
                'score': round(final_score, 2),
                'ai_similarity': round(float(ai_sim_scores[idx]), 4)  # Trả về để dễ giải thích khi demo
            })

        # Sắp xếp và lấy top 8
        sorted_recommendations = sorted(scored_recipes, key=lambda r: r['score'], reverse=True)[:8]

        return jsonify({
            'status': 'success',
            'total_analyzed': len(all_recipes),
            'recommendations': sorted_recommendations
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(port=5001, debug=True)