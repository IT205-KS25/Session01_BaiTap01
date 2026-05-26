# Lí do dữ liệu in ra sai vì các biến như tên tuổi triệu chứng bệnh không được chèn vào đúng phần mô tả của Phiếu Khám Bệnh

# Sửa mã nguồn:

print(' ---  HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---')
name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bệnh: ')

print(' -- PHIẾU KHÁM BỆNH -- ')
print('Tên bệnh nhân:', name_patient)
print('Tuổi:', age)
print('Triệu chứng:', symptom)