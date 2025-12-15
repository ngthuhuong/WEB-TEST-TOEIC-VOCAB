import pandas as pd

# Danh sách từ vựng bổ sung
data = [
    {"Term": "Footwear", "Definition": "Giày dép (nói chung)"},
    {"Term": "Anniversary", "Definition": "Lễ kỷ niệm, ngày kỷ niệm"},
    {"Term": "Consultation", "Definition": "Sự tham khảo, sự tư vấn, cuộc hội ý"},
    {"Term": "Absence", "Definition": "Sự vắng mặt"},
    {"Term": "No longer", "Definition": "Không còn ... nữa"},
    {"Term": "Urgent matter", "Definition": "Vấn đề khẩn cấp"},
    {"Term": "None of your business", "Definition": "Không phải chuyện của bạn"},
    {"Term": "Resident", "Definition": "Cư dân, người sinh sống tại một nơi"},
    {"Term": "Simplify", "Definition": "Đơn giản hóa"},
    {"Term": "Permit", "Definition": "Giấy phép (n) / Cho phép (v)"},
    {"Term": "Eager", "Definition": "Háo hức, thiết tha, hăm hở"},
    {"Term": "Dietary", "Definition": "Thuộc về chế độ ăn uống"},
    {"Term": "Restriction", "Definition": "Sự hạn chế, sự giới hạn"},
    {"Term": "Departure", "Definition": "Sự khởi hành, giờ khởi hành"},
    {"Term": "Across", "Definition": "Băng qua, ở bên kia"},
    {"Term": "Arrival", "Definition": "Sự đến nơi, việc tới nơi"},
    {"Term": "Esteem", "Definition": "Sự kính trọng, quý trọng"},
    {"Term": "Foresight", "Definition": "Tầm nhìn xa, sự lo xa"},
    {"Term": "Strategy", "Definition": "Chiến lược"},
    {"Term": "Bankruptcy", "Definition": "Sự phá sản"},
    {"Term": "Profitability", "Definition": "Khả năng sinh lời, lợi nhuận"},
    {"Term": "Reliable", "Definition": "Đáng tin cậy"},
    {"Term": "Straightforward", "Definition": "Thẳng thắn, dễ hiểu, đơn giản"},
    {"Term": "Suddenly", "Definition": "Đột ngột"},
    {"Term": "Gratitude", "Definition": "Lòng biết ơn"},
    {"Term": "Monetary", "Definition": "Thuộc về tiền tệ, tiền bạc"}
]

# Tạo DataFrame
df = pd.DataFrame(data)

# Xuất ra file Excel riêng biệt
file_name = "tu_vung_bo_sung.xlsx"
df.to_excel(file_name, index=False)

print(f"✅ Đã tạo xong file '{file_name}'!")
print("👉 Bạn hãy chạy 'streamlit run app.py' và upload file này để làm bài kiểm tra nhé.")