import pandas as pd
# pd là bí danh của pandas



# Đường dẫn đến file Excel
file_path = r'C:\Users\HLC\Desktop\canhan\Pytuhoc\Data_Pytuhoc\data_checkoutsep_py.xlsx'

# Đọc dữ liệu từ sheet 'data' của file Excel
df = pd.read_excel(file_path, sheet_name='data')
print(df.head())

# Lấy giá trị của cột 'Gift1_Gift2'
gift_column = df['Gift1_Gift2']

# In ra các giá trị trong cột 'Gift1_Gift2'
print(gift_column)

# Đường dẫn đến file Excel
file_path = r'C:\Users\HLC\Desktop\canhan\Pytuhoc\Data_Pytuhoc\data_checkoutsep_py.xlsx'

# Đọc dữ liệu từ sheet 'data' của file Excel
df = pd.read_excel(file_path, sheet_name='data')

# Lấy giá trị của cột 'Gift1_Gift2' từ dòng 1 đến dòng 10
# df.loc là phương thức trong Pandas để truy xuất dữ liệu theo chỉ số dòng và tên cột.
for i in range(10):  # Lặp từ dòng 0 đến dòng 9 (tương ứng với dòng 1 đến dòng 10 trong Excel)
    value = df.loc[i, 'Gift1_Gift2']
    print(f"Giá trị dòng {i + 1}: {value}")
# Lấy giá trị của cột 'Gift1_Gift2' tại dòng 7 (dòng 7 tương ứng với chỉ số 6 trong Python vì chỉ số bắt đầu từ 0)
value = df.loc[6, 'Gift1_Gift2']
# In ra giá trị
print(f"Giá trị của dòng 7 là: {value}")