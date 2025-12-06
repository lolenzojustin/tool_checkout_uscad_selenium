import random
import json
from screeninfo import get_monitors
import time
def sleep_very_very_short():
    time.sleep(random.choice([0.05, 0.07, 0.08, 0.1, 0.2, 0.5]))

def sleep_very_short():
    time.sleep(random.choice([0.6, 0.7, 0.8, 0.9, 1, 1.5, 1.2]))

def sleep_short():
    time.sleep(random.choice([1, 1.8, 2, 2.1, 2.2]))
def read_txt(path):  # Định nghĩa một hàm có tên read_txt, nhận vào tham số path (đường dẫn tệp).
    f = open(path, "r", encoding="utf-8")  # Mở tệp ở chế độ đọc ("r") tại đường dẫn đã chỉ định với mã hóa UTF-8.
    data = f.readlines()  # Đọc tất cả các dòng trong tệp và lưu vào biến data dưới dạng một danh sách.
    for i in range(len(data)):  # Duyệt qua tất cả các phần tử trong danh sách data.
        data[i] = data[i].replace("\n", "")  # Xóa ký tự xuống dòng ('\n') ở cuối mỗi dòng trong danh sách data.
    f.close()
    return data  # Trả về danh sách data đã được xử lý (không còn ký tự xuống dòng).

def gen_username_password():
    list_name = ['Binh', 'An','Anh','Thang','long','Hai','Nam']
    user = random.choice(list_name) + random.choice("._") + str(random.choice(range(100,99999)))+ random.choice("._") + random.choice("gffgergrtgadfa")
    password = "@" + random.choice("ZCXVDFDFGAFG") + user
    return user,password
def write_txt(path, data):  # Định nghĩa một hàm có tên write_txt, nhận vào tham số path (đường dẫn tệp) và data (dữ liệu cần ghi).
    f = open(path, "w", encoding="utf-8")  # Mở tệp ở chế độ ghi ("w") tại đường dẫn đã chỉ định với mã hóa UTF-8.
    for row in data:  # Duyệt qua từng phần tử (dòng) trong dữ liệu.
        f.write(row + "\n")  # Ghi từng dòng vào tệp và thêm dấu xuống dòng sau mỗi dòng.
def write_txt_a(path, data):
    f = open(path, "a", encoding="utf-8")
    for x in data:
        f.write(x + "\n")
    f.close()
def write_txt_a_dictionary(path, data):
    with open(path, "a", encoding="utf-8") as f:
        for entry in data:
            # Sử dụng json.dumps để chuyển dictionary thành chuỗi
            f.write(json.dumps(entry) + "\n")
def get_pos(position):
    for m in get_monitors():
        if m.is_primary == True:
            w = m.width
            h = m.height
            num_x = w//600
            num_y = h//600 + 1
            print("Số trình duyệt tối đa trên một hàng: ", num_x)
            x = position%num_x
            y = (position//num_x) if position//num_x < num_y else (position//num_x)//num_y
            return x*600, y*600
def read_json(path):
    f = open(path, "r", encoding="utf-8")
    data = json.loads(f.read())
    return data

def write_json(path, data):
    f = open(path, "w", encoding="utf-8")
    json.dump(data, f)