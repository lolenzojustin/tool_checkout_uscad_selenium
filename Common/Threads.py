# # from PySide6.QtCore import*
# # from Controller.sepController import Sep
# # import time
# # from utils import*
# # import threading
# # import pandas as pd  # Thêm pandas để đọc file Excel
# # # Biến toàn cục để theo dõi dòng hiện tại và đảm bảo đồng bộ giữa các luồng
# # row_index = 0
# # lock = threading.Lock()
# # class ThreadSep(QThread):
# #     signal_update = Signal(object,object)
# #     def __init__(self,index_thread,id_profile,type_browser,api_key,accs_path,birthday_month_thread,domain_thread,pass_thread,size_manhinh_thread,first_names_thread):
# #         super(ThreadSep, self).__init__()
# #         self.index_thread = index_thread
# #         self.id_profile= id_profile
# #         self.type_browser = type_browser
# #         self.api_key = api_key
# #         self.accs_path = accs_path
# #         self.birthday_month_thread = birthday_month_thread
# #         self.domain_thread = domain_thread
# #         self.pass_thread= pass_thread
# #         self.size_manhinh_thread = size_manhinh_thread
# #         self.first_names_thread = first_names_thread

# #     def run(self):
# #         success = 0
# #         dong = self.first_names_thread
# #         excel_ui = pd.read_excel(r"C:\Users\HLC\Desktop\canhan\Pytuhoc\Data_Pytuhoc\data_checkoutsep_py.xlsx")  # Thêm đường dẫn đúng vào file Excel
# #         # self.first_names_thread = excel_ui.loc[dong, 'FirstName']  # Lấy giá trị từ cột FirstName tại dòng i

# #         global row_index  # Sử dụng biến toàn cục row_index
# #         # Hàm này chỉ đc tên là rung vì hàm run này chạy trong QThread để tên khác thì nó ko chạy vì tên khác ko có trong QThread
# #         self.signal_update.emit(self.index_thread,[self.index_thread,"xxx","Đang khởi tạo trình duyệt..."])
        

# #         # excel_ui = pd.read_excel(r"C:\Users\HLC\Desktop\canhan\Pytuhoc\Data_Pytuhoc\data_checkoutsep_py.xlsx")  # Thêm đường dẫn đúng vào file Excel
# #         # dong_thread = excel_ui.loc[dong, 'FirstName']  # Lấy giá trị từ cột FirstName tại dòng i
# #         # đoạn này mới chỉ truyền thông số cho class Sep chứ chưa chạy

# #         # self.auto = Sep(
# #         #         type_browser =self.type_browser,
# #         #         position=self.index_thread,
# #         #         api_key=self.api_key,
# #         #         path_folder_profile=r"C:\Users\HLC\AppData\Local\Google\Chrome\User Data",
# #         #         id_profile = self.id_profile,
# #         #         birthday_month_sep = self.birthday_month_thread,
# #         #         domain_sep = self.domain_thread,
# #         #         pass_Sep = self.pass_thread,
# #         #         size_manhinh_Sep = self.size_manhinh_thread,
# #         #         first_names_sep = dong_thread
# #         # )
        


# #         # mail_password_data = {"email": mail, "password": self.pass_thread}
# #         while True:
# #                 # dong = int(self.first_names_thread) + int(success)
# #                 # excel_ui = pd.read_excel(r"C:\Users\HLC\Desktop\canhan\Pytuhoc\Data_Pytuhoc\data_checkoutsep_py.xlsx")  # Thêm đường dẫn đúng vào file Excel
# #                 dong2 = dong
# #                 dong_thread = excel_ui.loc[dong2, 'FirstName']  # Lấy giá trị từ cột FirstName tại dòng i
# #                 self.auto = Sep(
# #                 type_browser =self.type_browser,
# #                 position=self.index_thread,
# #                 api_key=self.api_key,
# #                 path_folder_profile=r"C:\Users\HLC\AppData\Local\Google\Chrome\User Data",
# #                 id_profile = self.id_profile,
# #                 birthday_month_sep = self.birthday_month_thread,
# #                 domain_sep = self.domain_thread,
# #                 pass_Sep = self.pass_thread,
# #                 size_manhinh_Sep = self.size_manhinh_thread,
# #                 first_names_sep = dong_thread
# #                 )

# #                 self.signal_update.emit(self.index_thread, [self.index_thread, "xxxx", f"Đang tạo acc lần thứ {success}..."])
# #                 # mail = self.auto.register()
# #                 mail_password_data = self.auto.register()  # Lấy dữ liệu email và password từ register()

# #                 # write_txt_a(path=f"{self.accs_path}", data=[mail])
# #                 write_txt_a_dictionary(path=self.accs_path, data=[mail_password_data])
# #                 print("lặp lại đi")
# #                 self.auto.logout()
# #                 print(self.accs_path,mail_password_data)
# #                 success += 1
# #                 dong2 += 1
# #         # self.signal_update.emit(self.index_thread, [self.index_thread, "xxxx", f"Đang tạo acc lần thứ {success}..."])
# #         #         # mail = self.auto.register()
# #         # mail_password_data = self.auto.register()  # Lấy dữ liệu email và password từ register()

# #         #         # write_txt_a(path=f"{self.accs_path}", data=[mail])
# #         # write_txt_a_dictionary(path=self.accs_path, data=[mail_password_data])
# #         # self.auto.logout()
# #         # print(self.accs_path,mail_password_data)
# #         # success += 1

# #     def stop(self):
# #         # hàm stop này có thể đổi tên được vì nó là hàm tự viết ko phải trong QThread
# #         self.signal_update.emit(self.index_thread,[self.index_thread,"xxx","Đã dừng"])
# #         try:
# #             self.auto.driver.close()
# #             self.auto.driver.quit()
# #         except:
# #             pass
# #         self.terminate()


# from PySide6.QtCore import*
# from Controller.sepController import Sep
# import time
# from utils import*
# import threading
# import pandas as pd  # Thêm pandas để đọc file Excel
# # DataFrame ở trong pandas là bộ nhớ lưu trữ dữ liệu liên quan đến file excel. Đọc, ghi đè lên file excel thông qua việc đọ, ghi đè lên DataFrame trước
# class ThreadSep(QThread):
#     signal_update = Signal(object, object)

#     def __init__(self, index_thread, id_profile, type_browser, api_key, accs_path, birthday_month_thread, domain_thread, pass_thread, size_manhinh_thread, first_names_thread):
#         super(ThreadSep, self).__init__()
#         self.index_thread = index_thread
#         self.id_profile = id_profile
#         self.type_browser = type_browser
#         self.api_key = api_key
#         self.accs_path = accs_path
#         self.birthday_month_thread = birthday_month_thread
#         self.domain_thread = domain_thread
#         self.pass_thread = pass_thread
#         self.size_manhinh_thread = size_manhinh_thread
#         self.first_names_thread = first_names_thread

#         # Tạo đối tượng Sep ngoài vòng lặp để tránh tạo lại mỗi lần
#         self.auto = Sep(
#             type_browser=self.type_browser,
#             position=self.index_thread,
#             api_key=self.api_key,
#             path_folder_profile=r"C:\Users\HLC\AppData\Local\Google\Chrome\User Data",
#             id_profile=self.id_profile,
#             birthday_month_sep=self.birthday_month_thread,
#             domain_sep=self.domain_thread,
#             pass_Sep=self.pass_thread,
#             size_manhinh_Sep=self.size_manhinh_thread,
#             first_names_sep=""  # Đây sẽ là giá trị mặc định, cập nhật sau mỗi lần lặp
#         )

#     def run(self):
#         success = 0
#         # dong = int(self.first_names_thread)

#         # Đọc dữ liệu từ file Excel
#         # excel_ui = pd.read_excel(r"C:\Users\HLC\Desktop\canhan\Pytuhoc\Data_Pytuhoc\data_checkoutsep_py.xlsx")

#         # global row_index  # Sử dụng biến toàn cục row_index
#         self.signal_update.emit(self.index_thread, [self.index_thread, "xxx", "Đang khởi tạo trình duyệt..."])

#         while True:
#             # Lấy chỉ số dòng đầu tiên mà TrangThai == 'F'
#             # dong = excel_ui[excel_ui['TrangThai'] == 'F'].index[0]



#             # # Cập nhật TrangThai thành 'T' sau khi lấy giá trị FirstName
#             # excel_ui.loc[dong, 'TrangThai'] = 'T'

#             # # Lưu lại DataFrame vào file Excel
#             # excel_ui.to_excel(r"C:\Users\HLC\Desktop\canhan\Pytuhoc\Data_Pytuhoc\data_checkoutsep_py.xlsx", index=False)
#             # print("đã chuyển F thành T")
#             # index=False đảm bảo rằng chỉ dữ liệu từ các cột được lưu lại, không bao gồm chỉ mục của DataFrame.

#             # Cập nhật tín hiệu để thông báo trạng thái
#             self.signal_update.emit(self.index_thread, [self.index_thread, "xxxx", f"Đang tạo acc lần thứ {success}..."])
            
#             # Lấy giá trị FirstName từ dòng này
#             # dong_thread = excel_ui.loc[dong, 'FirstName']
#             # print("dong là:", dong)
#             # # Cập nhật giá trị first_names_sep cho đối tượng self.auto
#             # self.auto.first_names_sep = dong_thread
#             # Lấy dữ liệu email và password từ register()
#             mail_password_data = self.auto.register()

#             # Ghi dữ liệu vào file
#             write_txt_a_dictionary(path=self.accs_path, data=[mail_password_data])

#             # Đăng xuất sau khi hoàn thành
#             self.auto.logout()
#             print(self.accs_path, mail_password_data)
#             # Lưu lại DataFrame vào file Excel sau khi thay đổi

#             # Tăng success và dong để xử lý dòng tiếp theo
#             success += 1  # Tăng success lên mỗi lần tạo tài khoản thành công
#             # dong += 1  # Tăng giá trị dong để lấy giá trị từ dòng tiếp theo trong DataFrame
#             # print("hết 1 vòng lăp")
#             # print("self.auto.first_names_sep là:",self.auto.first_names_sep)




#     def stop(self):
#         self.signal_update.emit(self.index_thread, [self.index_thread, "xxx", "Đã dừng"])
#         try:
#             self.auto.driver.close()
#             self.auto.driver.quit()
#         except:
#             pass
#         self.terminate()



from PySide6.QtCore import*
from Controller.sepController import Sep
import time
from utils import*
class ThreadSep(QThread):
    signal_update = Signal(object,object)
    def __init__(self,index_thread,id_profile,type_browser,api_key,accs_path,birthday_month_thread,domain_thread,pass_thread,size_manhinh_thread):
        super(ThreadSep, self).__init__()
        self.index_thread = index_thread
        self.id_profile= id_profile
        self.type_browser = type_browser
        self.api_key = api_key
        self.accs_path = accs_path
        self.birthday_month_thread = birthday_month_thread
        self.domain_thread = domain_thread
        self.pass_thread= pass_thread
        self.size_manhinh_thread = size_manhinh_thread
    def run(self):
        # Hàm này chỉ đc tên là rung vì hàm run này chạy trong QThread để tên khác thì nó ko chạy vì tên khác ko có trong QThread
        self.signal_update.emit(self.index_thread,[self.index_thread,"xxx","Đang khởi tạo trình duyệt..."])

        self.auto = Sep(
                type_browser =self.type_browser,
                position=self.index_thread,
                api_key=self.api_key,
                path_folder_profile=r"C:\Users\HLC\AppData\Local\Google\Chrome\User Data",
                id_profile = self.id_profile,
                birthday_month_sep = self.birthday_month_thread,
                domain_sep = self.domain_thread,
                pass_Sep = self.pass_thread,
                size_manhinh_Sep = self.size_manhinh_thread
        )
        success = 0
        # mail_password_data = {"email": mail, "password": self.pass_thread}
        while True:
            self.signal_update.emit(self.index_thread, [self.index_thread, "xxxx", f"Đang tạo acc lần thứ {success}..."])
            # mail = self.auto.register()
            mail_password_data = self.auto.register()  # Lấy dữ liệu email và password từ register()

            # write_txt_a(path=f"{self.accs_path}", data=[mail])
            # write_txt_a_dictionary(path=self.accs_path, data=[mail_password_data])
            self.auto.logout()
            print(self.accs_path,mail_password_data)
            success += 1
    def stop(self):
        # hàm stop này có thể đổi tên được vì nó là hàm tự viết ko phải trong QThread
        self.signal_update.emit(self.index_thread,[self.index_thread,"xxx","Đã dừng"])
        try:
            self.auto.driver.close()
            self.auto.driver.quit()
        except:
            pass
        self.terminate()