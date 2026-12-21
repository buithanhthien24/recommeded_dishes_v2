# Recommended Dishes API v2 (AI-Powered)

API gợi ý công thức nấu ăn thông minh cho hệ thống **The Family Kitchen Hub**, được nâng cấp từ cơ chế chấm điểm cứng (**Rule-Based**) sang mô hình **Hybrid Recommender System** (Hard Filter + Content-Based Filtering dùng TF-IDF & Cosine Similarity).

---

## 🚀 Những điểm đã cập nhật so với phiên bản cũ

| Tiêu chí                  | Phiên bản cũ (Rule-Based)                              | Phiên bản mới (v2 - Hybrid AI)                                                                                                             |
| :------------------------ | :----------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------- |
| **Thuật toán gợi ý**      | Cộng điểm thủ công (`if-else`, trọng số cố định).      | **TF-IDF & Cosine Similarity** đo độ tương đồng vector giữa hồ sơ gia đình và công thức nấu ăn.                                            |
| **An toàn dị ứng**        | Lọc cứng theo danh sách `allergies`.                   | **Giữ nguyên Hard Filter** làm màng lọc an toàn tuyệt đối trước khi đưa vào AI xếp hạng.                                                   |
| **Độ quan trọng từ khóa** | Mọi mục tiêu (`health_goals`) đều cộng đều `+5` điểm.  | TF-IDF tự động đánh trọng số cao hơn cho các từ khóa/nguyên liệu đặc trưng, ít phổ biến.                                                   |
| **Tối ưu tồn kho & HSD**  | Cộng điểm cố định khi có nguyên liệu hoặc sắp hết hạn. | Kết hợp điểm tương đồng AI (`ai_similarity`) với bonus giải cứu thực phẩm sắp hết hạn (< 3 ngày) và điểm phạt khi thiếu nguyên liệu chính. |
| **Khả năng mở rộng**      | Khó mở rộng sang học máy.                              | Dễ dàng tích hợp thêm lịch sử món ăn yêu thích hoặc thay bước chấm điểm cuối bằng mô hình Machine Learning đã train.                       |
| **Dữ liệu trả về**        | Chỉ trả về `recipe_id` và `score`.                     | Trả về thêm **`ai_similarity`** (0.0 → 1.0) để dễ dàng kiểm thử, giải thích và demo.                                                       |

---

## 📂 Cấu trúc thư mục

```text
Recommended_dishes_v2/
├── main.py         # Server Flask chạy API gợi ý AI (Port 5001)
├── test_api.py     # Script Python gửi request mẫu để kiểm thử API
└── README.md       # Tài liệu hướng dẫn và ghi chú cập nhật
```
