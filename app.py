import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
hovaten = [
    "Phan Thị Thúy An", "Trần Văn Bình", "Phạm Ngọc Cát Tường",
    "Dương Trần Tấn Phát", "Võ Yến Vy", "Nguyễn Thùy Trang",
    "Ngô Hoàng Minh", "Lâm Bảo Ngọc", "Nguyễn Phú Cường",
    "Đặng Thị Xuân Nghi"
]
diemchuyencan = [9, 7, 10, 9.5, 8.5, 10, 9, 9.5, 9, 10]
diemgiuaky = [8.5, 6.5, 9, 8.3, 9.5, 9.5, 8.5, 9.5, 10, 9.5]
diemcuoiky = [9.5, 8, 9.5, 9.5, 9, 9.5, 9, 10, 9.5, 9.3]
def xeploai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"
danhsachtongket = []
danhsachxeploai = []
for i in range(len(hovaten)):
    diemtongket = 0.2 * diemchuyencan[i] + 0.3 * diemgiuaky[i] + 0.5 * diemcuoiky[i]
    diemtongket = round(diemtongket, 2)
    danhsachtongket.append(diemtongket)
    danhsachxeploai.append(xeploai(diemtongket))
df = pd.DataFrame({
    "Họ và tên": hovaten,
    "Chuyên cần": diemchuyencan,
    "Giữa kỳ": diemgiuaky,
    "Cuối kỳ": diemcuoiky,
    "Tổng kết": danhsachtongket,
    "Xếp loại": danhsachxeploai
})
df.index = df.index + 1
st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)
tongdiem = 0
sosinhviendat = 0
diemcaonhat = danhsachtongket[0]
tencaonhat = hovaten[0]
diemthapnhat = danhsachtongket[0]
tenthapnhat = hovaten[0]
for i in range(len(hovaten)):
    diem = danhsachtongket[i]
    tongdiem += diem
    if diem > diemcaonhat:
        diemcaonhat = diem
        tencaonhat = hovaten[i]
    if diem < diemthapnhat:
        diemthapnhat = diem
        tenthapnhat = hovaten[i]
    if diem >= 5:
        sosinhviendat += 1
diemtrungbinh = round(tongdiem / len(hovaten), 2)
st.subheader("Thống kê chung")
col1, col2 = st.columns(2)
with col1:
    st.metric("Điểm trung bình của lớp", f"{diemtrungbinh}")
    st.success(f"**Cao nhất:** {tencaonhat} ({diemcaonhat} điểm)")
with col2:
    st.metric("Số sinh viên đạt (≥ 5.0)", f"{sosinhviendat} sinh viên")
    st.error(f"**Thấp nhất:** {tenthapnhat} ({diemthapnhat} điểm)")
st.subheader("Tra cứu điểm cá nhân")
ten_chon = st.selectbox("Chọn sinh viên để xem chi tiết:", hovaten)
sv = df[df["Họ và tên"] == ten_chon].iloc[0]
st.info(f"""
- **Chuyên cần:** {sv['Chuyên cần']}
- **Giữa kỳ:** {sv['Giữa kỳ']}
- **Cuối kỳ:** {sv['Cuối kỳ']}
- **Điểm tổng kết:** {sv['Tổng kết']}
- **Xếp loại:** {sv['Xếp loại']}
""")
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(df["Họ và tên"], df["Tổng kết"], color="#5D90F5")
ax.invert_yaxis()
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên", fontsize=14, fontweight="bold")
ax.set_xlabel("Điểm tổng kết", fontsize=12)
ax.set_ylabel("Tên sinh viên", fontsize=12)
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)
st.pyplot(fig)
st.markdown("---")
st.caption("Ứng dụng được tạo bởi: Võ Yến Trang - MSSV: 082308002088")
