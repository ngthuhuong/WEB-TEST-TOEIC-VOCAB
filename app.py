import streamlit as st
import pandas as pd
import random

# Cấu hình trang
st.set_page_config(page_title="Auto Quiz", layout="wide")
st.title("🤖 Ứng dụng thi trắc nghiệm tự động")
st.markdown("Chỉ cần upload file Excel gồm 2 cột: **Term** (Từ vựng) và **Definition** (Nghĩa).")

# --- 1. UPLOAD FILE ---
uploaded_file = st.sidebar.file_uploader("Upload file Excel từ vựng", type=["xlsx"])

if uploaded_file:
    # Đọc file Excel, giả sử cột 1 là Từ, cột 2 là Nghĩa
    df = pd.read_excel(uploaded_file)

    # Đổi tên cột cho chuẩn để dễ xử lý
    df.columns = ['Term', 'Definition']

    # Loại bỏ hàng trống
    df = df.dropna()

    st.sidebar.success(f"Đã tải {len(df)} từ vựng!")

    # --- 2. CẤU HÌNH BÀI THI ---
    st.sidebar.header("Cài đặt")
    num_q = st.sidebar.slider("Số lượng câu hỏi:", 1, len(df), min(10, len(df)))

    if st.sidebar.button("Bắt đầu làm bài / Trộn lại"):
        st.session_state.quiz_data = []
        st.session_state.submitted = False

        # Chọn ngẫu nhiên n từ vựng để hỏi
        questions_pool = df.sample(n=num_q).reset_index(drop=True)

        for idx, row in questions_pool.iterrows():
            correct_def = row['Definition']
            term = row['Term']

            # Lấy 3 đáp án sai ngẫu nhiên từ toàn bộ danh sách (trừ đáp án đúng)
            wrong_answers = df[df['Definition'] != correct_def]['Definition'].sample(n=3).tolist()

            # Tạo danh sách lựa chọn và trộn đều
            options = wrong_answers + [correct_def]
            random.shuffle(options)

            st.session_state.quiz_data.append({
                "question": term,
                "correct": correct_def,
                "options": options
            })

    # --- 3. HIỂN THỊ BÀI THI ---
    if 'quiz_data' in st.session_state and st.session_state.quiz_data:
        with st.form("quiz_form"):
            user_choices = {}

            for i, item in enumerate(st.session_state.quiz_data):
                st.subheader(f"Câu {i + 1}: {item['question']}")
                # Hiển thị dạng Radio button
                choice = st.radio(
                    "Chọn nghĩa đúng:",
                    item['options'],
                    key=f"q_{i}",
                    index=None
                )
                user_choices[i] = choice
                st.write("---")

            submitted = st.form_submit_button("Nộp bài")

            if submitted:
                st.session_state.submitted = True

        # --- 4. CHẤM ĐIỂM ---
        if st.session_state.submitted:
            score = 0
            total = len(st.session_state.quiz_data)

            st.header("Kết quả chi tiết")

            for i, item in enumerate(st.session_state.quiz_data):
                user_ans = user_choices.get(i)
                correct_ans = item['correct']

                if user_ans == correct_ans:
                    score += 1
                    st.success(f"Câu {i + 1}: '{item['question']}' - ✅ Chính xác!")
                else:
                    st.error(f"Câu {i + 1}: '{item['question']}' - ❌ Sai")
                    st.markdown(f"Bạn chọn: *{user_ans}*")
                    st.info(f"👉 Đáp án đúng: **{correct_ans}**")

            st.sidebar.markdown("---")
            st.sidebar.metric(label="ĐIỂM SỐ", value=f"{score}/{total}")

else:
    st.info("👈 Vui lòng tải file Excel lên để bắt đầu.")