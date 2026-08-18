import streamlit as st
import pandas as pd
import sqlite3

# 1. Tạo và Kết nối Cơ sở dữ liệu (Database)
# Nếu file food_data.db chưa có, SQLite sẽ tự động tạo mới
conn = sqlite3.connect('food_data.db')
c = conn.cursor()

# Tạo bảng (Table) nếu chưa tồn tại
# Bảng này có các cột: id, Tên thực phẩm, Loại, Công dụng, Ghi chú
c.execute('''
    CREATE TABLE IF NOT EXISTS foods
    (id INTEGER PRIMARY KEY AUTOINCREMENT, 
     name TEXT, 
     category TEXT, 
     benefits TEXT, 
     notes TEXT)
''')
conn.commit()

# --- GIAO DIỆN WEB ---

st.title("🍏 Sổ tay Dinh dưỡng Cá nhân")
st.write("Quản lý và tra cứu công dụng của các loại thực phẩm hàng ngày.")

# 2. Form để thêm dữ liệu mới (Nhập thông tin từ mô hình/người dùng)
st.header("➕ Thêm Thực Phẩm Mới")
with st.form("add_food_form", clear_on_submit=True):
    col1, col2 = st.columns(2)
    with col1:
        food_name = st.text_input("Tên thực phẩm (VD: Tỏi, Mật ong)")
        category = st.selectbox("Phân loại", ["Rau củ", "Trái cây", "Thịt/Cá", "Gia vị", "Đồ uống", "Khác"])
    with col2:
        benefits = st.text_area("Công dụng chính (VD: Tăng đề kháng, giảm ho)")
        notes = st.text_input("Ghi chú thêm")

    submitted = st.form_submit_button("Lưu vào cơ sở dữ liệu")

    if submitted and food_name:
        # Chèn dữ liệu vào bảng
        c.execute("INSERT INTO foods (name, category, benefits, notes) VALUES (?, ?, ?, ?)",
                  (food_name, category, benefits, notes))
        conn.commit()
        st.success(f"Đã thêm '{food_name}' thành công!")

# 3. Hiển thị dữ liệu dưới dạng Bảng (Table)
st.header("📊 Bảng Thống Kê Thực Phẩm")

# Đọc dữ liệu từ SQLite đưa vào Pandas DataFrame để hiển thị đẹp hơn
df = pd.read_sql_query("SELECT * FROM foods", conn)

if not df.empty:
    # Đổi tên cột cho đẹp
    df.columns = ["ID", "Tên Thực Phẩm", "Phân Loại", "Công Dụng", "Ghi Chú"]

    # Hiển thị bảng tương tác (có thể sắp xếp, lọc)
    st.dataframe(df, use_container_width=True, hide_index=True)
else:
    st.info("Chưa có dữ liệu. Hãy thêm thực phẩm đầu tiên ở form bên trên nhé!")