import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# 1. Tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Dữ liệu 10 sinh viên
data = {
    'Họ tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyên cần': [8.0, 9.0, 7.0, 9.5, 8.0, 6.0, 9.0, 7.5, 8.5, 9.5],
    'Giữa kỳ': [7.5, 8.0, 6.0, 8.5, 7.0, 5.5, 8.0, 7.0, 7.5, 9.0],
    'Cuối kỳ': [8.0, 8.0, 6.5, 9.0, 7.5, 6.0, 8.5, 7.0, 7.5, 9.5]
}
df = pd.DataFrame(data)
df['Tổng kết'] = (0.2 * df['Chuyên cần'] + 0.3 * df['Giữa kỳ'] + 0.5 * df['Cuoi_ky' if 'Cuoi_ky' in df else 'Cuối kỳ']).round(2)

def xep_loai(diem):
    if diem >= 8.5: return 'Giỏi'
    elif diem >= 7.0: return 'Khá'
    elif diem >= 5.0: return 'Trung bình'
    else: return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

# 2. Hiển thị bảng điểm
st.subheader("1. Bảng điểm tổng hợp")
st.dataframe(df, use_container_width=True, hide_index=True)

# 3. Thống kê
st.subheader("2. Thống kê lớp học")
diem_tb = df['Tổng kết'].mean()
sv_cao = df.loc[df['Tổng kết'].idxmax()]
sv_thap = df.loc[df['Tổng kết'].idxmin()]
so_sv_dat = (df['Tổng kết'] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diem_tb:.2f}")
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{so_sv_dat} / {len(df)} SV")
with col2:
    st.metric("Cao nhất", f"{sv_cao['Họ tên']} ({sv_cao['Tổng kết']})")
    st.metric("Thấp nhất", f"{sv_thap['Họ tên']} ({sv_thap['Tổng kết']})")

# 4. Danh sách chọn sinh viên
st.subheader("3. Tra cứu điểm theo sinh viên")
selected_sv = st.selectbox("Chọn sinh viên cần xem điểm:", df['Họ tên'])
sv_info = df[df['Họ tên'] == selected_sv].iloc[0]

st.info(f"""
**Thông tin sinh viên: {sv_info['Họ tên']}**
- Chuyên cần: **{sv_info['Chuyên cần']}** | Giữa kỳ: **{sv_info['Giữa kỳ']}** | Cuối kỳ: **{sv_info['Cuối kỳ']}**
- Điểm tổng kết: **{sv_info['Tổng kết']}** — Xếp loại: **{sv_info['Xếp loại']}**
""")

# 5. Biểu đồ
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 4.5))
bars = ax.barh(df['Họ tên'], df['Tổng kết'], color='#4A90E2')
ax.invert_yaxis()
ax.set_xlim(0, 10.5)
ax.set_title('ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN', fontweight='bold')
ax.set_xlabel('Điểm tổng kết')
ax.grid(axis='x', linestyle='--', alpha=0.5)

for bar in bars:
    width = bar.get_width()
    ax.text(width + 0.15, bar.get_y() + bar.get_height()/2, f'{width:.2f}', va='center', fontsize=9)

st.pyplot(fig)

# 6. Họ tên và MSSV chữ nhỏ ở cuối trang
st.markdown("---")
st.caption("Người thực hiện: [Ngô Gia Hân] - MSSV: [045308004118]")
