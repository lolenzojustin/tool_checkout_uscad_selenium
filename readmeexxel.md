# Bước 1: Cài đặt các thư viện cần thiết

# Chạy câu lệnh sau trong terminal nếu bạn chưa cài đặt pandas và openpyxl

# pip install pandas openpyxl

# Bước 2: Import thư viện

import pandas as pd

# Bước 3: Đọc dữ liệu từ file Excel

# Đọc dữ liệu từ file Excel vào DataFrame

df = pd.read_excel('file_input.xlsx')

# Xem qua dữ liệu đầu tiên trong file Excel

print(df.head())

# Bước 4: Gắn giá trị vào DataFrame

# Cập nhật giá trị cho toàn bộ cột 'ColumnName'

df['ColumnName'] = 'New Value'

# Cập nhật giá trị cho một ô cụ thể (ví dụ: dòng 0, cột 'ColumnName')

df.at[0, 'ColumnName'] = 'Updated Value'

# Cập nhật giá trị cho các ô thỏa mãn điều kiện

df.loc[df['ColumnName'] == 'Condition', 'AnotherColumn'] = 'New Value'

# Bước 5: Lưu lại dữ liệu vào file Excel mới

# Lưu DataFrame vào file Excel mới, không ghi cột index

df.to_excel('file_output.xlsx', index=False)

# Nếu muốn ghi đè lên file Excel cũ, bạn có thể làm như sau:

# df.to_excel('file_input.xlsx', index=False)
