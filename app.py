import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN-")

# #1 Tạo danh sách sinh viên
tieude = ["Họ và tên:", "Chuyên cần:", "Giữa kỳ:", "Cuối kỳ:", "Tổng kết:", "Xếp loại:"]
sv1 = ["An", 8.0, 7.5, 7.8]
sv2 = ["Bình", 8.5, 8.0, 8.4]
sv3 = ["Chi", 7.0, 6.5, 6.2]
sv4 = ["Dũng", 9.0, 9.0, 9.4]
sv5 = ["Hà", 7.5, 7.0, 7.2]
sv6 = ["Lan", 6.0, 5.5, 6.0]
sv7 = ["Minh", 8.5, 8.5, 8.8]
sv8 = ["Nam", 7.0, 6.5, 7.2]
sv9 = ["Phúc", 8.0, 7.0, 7.6]
sv10 = ["Trang", 9.5, 9.0, 9.5]
ds = [sv1, sv2, sv3, sv4, sv5, sv6, sv7, sv8, sv9, sv10]

# #2 Tính điểm tổng kết & #3 Xếp loại sinh viên
for sv in ds:
    tong_ket = round(0.2 * sv[1] + 0.3 * sv[2] + 0.5 * sv[3], 2)

    if tong_ket >= 8.5:
        xep_loai = "Giỏi"
    elif tong_ket >= 7.0:
        xep_loai = "Khá"
    elif tong_ket >= 5.0:
        xep_loai = "Trung bình"
    else:
        xep_loai = "Yếu"

    sv.append(tong_ket)
    sv.append(xep_loai)

# #4 Thống kê
diem_tb = sum(sv[4] for sv in ds) / len(ds)
sv_cao_nhat = ds[0]
sv_thap_nhat = ds[0]
so_dat = 0
for sv in ds:
    if sv[4] > sv_cao_nhat[4]:
        sv_cao_nhat = sv
    if sv[4] < sv_thap_nhat[4]:
        sv_thap_nhat = sv
    if sv[4] >= 5.0:
        so_dat += 1

# Tạo DataFrame hiển thị bảng điểm
df = pd.DataFrame(
    ds,
    columns=["Họ tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ", "Tổng kết", "Xếp loại"],
)

st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
col2.metric("Cao nhất", f"{sv_cao_nhat[0]} ({sv_cao_nhat[4]})")
col3.metric("Thấp nhất", f"{sv_thap_nhat[0]} ({sv_thap_nhat[4]})")
col4.metric("Số SV đạt", f"{so_dat}/{len(ds)}")

# Selectbox chọn sinh viên
st.subheader("Tra cứu điểm từng sinh viên")
ten_chon = st.selectbox("Chọn sinh viên", [sv[0] for sv in ds])
sv_chon = next(sv for sv in ds if sv[0] == ten_chon)

st.write(f"**{tieude[0]}** {sv_chon[0]}")
st.write(f"**{tieude[1]}** {sv_chon[1]}")
st.write(f"**{tieude[2]}** {sv_chon[2]}")
st.write(f"**{tieude[3]}** {sv_chon[3]}")
st.write(f"**{tieude[4]}** {sv_chon[4]}")
st.write(f"**{tieude[5]}** {sv_chon[5]}")

# Biểu đồ cột điểm tổng kết
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 5))
ax.barh(df["Họ tên"][::-1], df["Tổng kết"][::-1])
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
plt.tight_layout()
st.pyplot(fig)

# Thông báo qua môn / trượt môn gọn dưới phần tra cứu (tuỳ chọn)
with st.expander("Xem thông báo từng sinh viên (kiểu in trên Colab)"):
    for sv in ds:
        trang_thai = (
            "Bạn đã qua môn. Xin chúc mừng bạn"
            if sv[4] >= 5.0
            else "Bạn trượt rồi. Lần sau cố gắng hơn nhé!"
        )
        st.write(f"- **{sv[0]}** ({sv[4]} - {sv[5]}): {trang_thai}")

# Footer chữ nhỏ ở cuối trang
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center; margin-top: 32px;'>"
    "Người tạo ứng dụng: Nguyễn Thị Thanh Ngân - MSSV: [Điền MSSV của bạn]"
    "</p>",
    unsafe_allow_html=True,
)