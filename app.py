import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Họ tên": [
        "Nguyễn Văn An", "Trần Thị Bình", "Lê Minh Chi", "Phạm Quốc Dũng", "Hoàng Thu Hà",
        "Đỗ Mỹ Lan", "Vũ Đức Minh", "Bùi Phương Nam", "Đặng Ngọc Phúc", "Ngô Thùy Trang"
    ],
    "Chuyên cần": [8.0, 9.0, 7.0, 9.5, 7.5, 6.5, 8.5, 7.0, 8.0, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 7.0, 7.5, 9.0],
    "Cuối kỳ": [7.8, 8.5, 6.0, 9.2, 7.0, 5.5, 8.8, 6.8, 7.5, 9.5],
}

df = pd.DataFrame(data)
df["Tổng kết"] = (
    0.20 * df["Chuyên cần"]
    + 0.30 * df["Giữa kỳ"]
    + 0.50 * df["Cuối kỳ"]
).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

# Bảng điểm đầy đủ
st.subheader("Bảng điểm lớp")
st.dataframe(
    df[["Họ tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ", "Tổng kết", "Xếp loại"]],
    use_container_width=True,
    hide_index=True,
)

# Thống kê
diem_tb = df["Tổng kết"].mean()
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_dat = int((df["Tổng kết"] >= 5.0).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_max['Tổng kết']:.2f}", sv_max["Họ tên"])
c3.metric("Thấp nhất", f"{sv_min['Tổng kết']:.2f}", sv_min["Họ tên"])
c4.metric("Số SV đạt", f"{so_dat}/{len(df)}")

# Chọn sinh viên xem chi tiết
st.subheader("Tra cứu sinh viên")
selected_sv = st.selectbox("Chọn sinh viên", df["Họ tên"].tolist())
row = df[df["Họ tên"] == selected_sv].iloc[0]

col_a, col_b, col_c, col_d, col_e = st.columns(5)
col_a.metric("Chuyên cần", row["Chuyên cần"])
col_b.metric("Giữa kỳ", row["Giữa kỳ"])
col_c.metric("Cuối kỳ", row["Cuối kỳ"])
col_d.metric("Điểm tổng kết", row["Tổng kết"])
col_e.metric("Xếp loại", row["Xếp loại"])

# Biểu đồ cột
st.subheader("Biểu đồ điểm tổng kết")
df_plot = df.sort_values("Tổng kết", ascending=True)
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df_plot["Họ tên"], df_plot["Tổng kết"])
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)
plt.tight_layout()
st.pyplot(fig)

# Footer nhỏ ở cuối trang
st.markdown(
    "<p style='font-size:12px; color:gray; text-align:center;'>Người tạo: Nguyễn Trần Tuyết Hân  - MSSV:082308012385</p>",
    unsafe_allow_html=True,
)
