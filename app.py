# 1. Tạo frame
import pandas as pd
import matplotlib.pyplot as plt
stt = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
ho_ten = ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang']
chuyen_can = [8.0, 8.5, 7.0, 9.5, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5]
giua_ky = [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 6.5, 7.0, 9.0]
cuoi_ky = [8.0, 8.5, 6.5, 9.0, 7.5, 6.0, 8.5, 7.5, 8.0, 9.5]
bang_diem = pd.DataFrame({
    'STT': stt,
    'Họ và tên': ho_ten,
    'Chuyên cần': chuyen_can,
    'Giữa kỳ': giua_ky,
    'Cuối kỳ': cuoi_ky
})
print(bang_diem.to_string(index=False))
print("****")
# 2. Tính điểm tổng kết
tong_ket = []
for i in range(len(ho_ten)):
    diem = 0.2 * chuyen_can[i] + 0.3 * giua_ky[i] + 0.5 * cuoi_ky[i]
    diem = round(diem, 2)
    tong_ket.append(diem)
bang_diem['Tong_ket'] = tong_ket
print(bang_diem.to_string(index=False))
print("****")
# 3. Xếp loại sinh viên
xep_loai = []
for diem in tong_ket:
    if diem >= 8.5:
        loai = 'Giỏi'
    elif diem >= 7.0:
        loai = 'Khá'
    elif diem >= 5.0:
        loai = 'Trung bình'
    else:
        loai = 'Yếu'
    xep_loai.append(loai)
bang_diem['Xep_loai'] = xep_loai
print(bang_diem.to_string(index=False))
print("****")
# 4. Thống kê
tong_diem = 0
for d in tong_ket:
    tong_diem = tong_diem + d
diem_tb = round(tong_diem / len(tong_ket), 2)
diem_cao_nhat = tong_ket[0]
ten_cao_nhat = ho_ten[0]
diem_thap_nhat = tong_ket[0]
ten_thap_nhat = ho_ten[0]
so_sv_dat = 0
for i in range(len(tong_ket)):
    if tong_ket[i] > diem_cao_nhat:
        diem_cao_nhat = tong_ket[i]
        ten_cao_nhat = ho_ten[i]
    if tong_ket[i] < diem_thap_nhat:
        diem_thap_nhat = tong_ket[i]
        ten_thap_nhat = ho_ten[i]
    if tong_ket[i] >= 5.0:
        so_sv_dat = so_sv_dat + 1
print('Điểm tổng kết trung bình của lớp:', diem_tb)
print('Sinh viên có điểm cao nhất:', ten_cao_nhat, 'với', diem_cao_nhat,'điểm')
print('Sinh viên có điểm thấp nhất:', ten_thap_nhat, 'với', diem_thap_nhat,'điểm')
print('Số sinh viên đạt (>= 5):', so_sv_dat)
print("****")
# 5. Trực quan hóa
import matplotlib.pyplot as plt
plt.figure(figsize=(7, 5))
plt.barh(ho_ten, tong_ket, color='#6c9ef8', height=0.65)
plt.gca().invert_yaxis()
plt.title('Biểu đồ điểm tổng kết của 10 sinh viên')
plt.xlim(0, 10)
plt.xticks([0, 2.5, 5, 7.5, 10])
plt.grid(axis='x', linestyle='--', alpha=0.4)
plt.gca().set_axisbelow(True)
plt.tight_layout()
plt.show()
