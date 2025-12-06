from Controller.sepController import Sep
from threading import Thread
import time
def scrips(pos,id_profile):
    auto = Sep(
                type_browser ="Gologin",
                position=pos,
                api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI2Njg3NjM4ZTEyNWE1MDljN2U1NzM3YWYiLCJ0eXBlIjoiZGV2Iiwiand0aWQiOiI2NmJhMWUzYThmNTgzZGYzMTFjYmQ1ZDMifQ.oE7SHa0iItTolKBRnMGcQkN5OEO9OLR5MNQ-7DYG4xE",
                path_folder_profile=r"C:\Users\HLC\AppData\Local\Google\Chrome\User Data",
                id_profile = id_profile)
    while True:
        auto.register()
        auto.logout()

list_thread = []
list_profile = ["684cb07313f25f0c7a1b89a5","6855324d89e74ecb0d4294d4"]
for i in range(2):
    # tạo luồng
    thread = Thread(target=scrips, args=(i,list_profile[i],))
    # thêm luồng vào list_thread
    list_thread.append(thread)

print(list_thread)
for i in range(2):
    # cho khởi chạy từng luồng
    list_thread[i].start()
    time.sleep(2)

for i in range(2):
    # join các luồng vào để chạy cùng với nhau
    list_thread[i].join()
