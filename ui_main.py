
from PySide6.QtCore import *
from PySide6.QtCore import QObject, Qt
from PySide6.QtGui import *
from PySide6.QtWidgets import *
from PySide6.QtWidgets import QWidget
from Common.Threads import ThreadSep
import time
from utils import *
import pandas as pd  # Thêm pandas để đọc file Excel


class Ui_MainWindow(QMainWindow):

    def __init__(self):
        super(Ui_MainWindow, self).__init__()

        # set up cầu hình chung
        try:
            configs = read_json(path="./configs.json")
        except:
            pass

        self.resize(650, 800)
        self.setWindowTitle("Tool Sep")
        self.centralwidget = QWidget(self)
        self.centralwidget.setObjectName(u"centralwidget")

        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setObjectName(u"gridLayout")

        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setMinimumSize(QSize(0, 300))
        self.groupBox.setMaximumSize(QSize(300, 16777215))
        self.groupBox.setTitle("Cấu hình chung")
        self.gridLayout.addWidget(self.groupBox, 0, 0, 1, 1)

        self.gridLayout_groupbox = QGridLayout(self.groupBox)
        self.gridLayout_groupbox.setObjectName(u"gridLayout_groupbox")


        # Giao diện bên tay trái ở trên cùng
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")
        self.label.setText("Loại trình duyệt:")
        self.gridLayout_groupbox.addWidget(self.label, 0, 0, 1, 1)

        self.comboBox_type_browser = QComboBox(self.groupBox)
        self.comboBox_type_browser.addItems(["Chrome", "Gologin"])
        try:
            self.comboBox_type_browser.setCurrentText(configs["type_browser"])
        except:
            pass
        self.gridLayout_groupbox.addWidget(self.comboBox_type_browser, 0, 1, 1, 1)

        # api_key
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")
        self.label.setText("Api trình duyệt:")
        self.gridLayout_groupbox.addWidget(self.label, 1, 0, 1, 1)

        self.lineEdit_api_browser = QLineEdit(self.groupBox)
        self.lineEdit_api_browser.setObjectName(u"lineEdit_api_browser")
        try:
            self.lineEdit_api_browser.setText(configs["api_key"])
        except:
            pass
        self.gridLayout_groupbox.addWidget(self.lineEdit_api_browser, 1, 1, 1, 1)

        # đường đẫn accs_path
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")
        self.label.setText("path lưu TK vào file.txt")
        self.gridLayout_groupbox.addWidget(self.label, 2, 0, 1, 1)

        self.lineEdit_path_browser = QLineEdit(self.groupBox)
        self.lineEdit_path_browser.setObjectName(u"lineEdit_path_browser")
        try:
            self.lineEdit_path_browser.setText(configs["accs_path"])
        except:
            pass
        self.gridLayout_groupbox.addWidget(self.lineEdit_path_browser, 2, 1, 1, 1)

        # Phiên bản trình duyệt
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")
        self.label.setText("Phiển bản trình duyệt:")
        self.gridLayout_groupbox.addWidget(self.label, 3, 0, 1, 1)

        self.comboBox_version_browser = QComboBox(self.groupBox)
        self.comboBox_version_browser.addItems(["121", "122", "123", "124","131","134"])
        self.gridLayout_groupbox.addWidget(self.comboBox_version_browser, 3, 1, 1, 1)

        # Tháng sinh nhật birthday_month
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")
        self.label.setText("Tháng sinh nhật")
        self.gridLayout_groupbox.addWidget(self.label, 4, 0, 1, 1)

        self.comboBox_birthday_month = QComboBox(self.groupBox)
        self.comboBox_birthday_month.setObjectName(u"comboBox_birthday_month")
        self.comboBox_birthday_month.addItems([
            "Tháng 1", "Tháng 2", "Tháng 3", "Tháng 4", "Tháng 5", "Tháng 6",
            "Tháng 7", "Tháng 8", "Tháng 9", "Tháng 10", "Tháng 11", "Tháng 12"
        ])

        try:
            # Chọn tháng từ configs
            month_index = ["Tháng 1", "Tháng 2", "Tháng 3", "Tháng 4", "Tháng 5", "Tháng 6", "Tháng 7", "Tháng 8", "Tháng 9", "Tháng 10", "Tháng 11", "Tháng 12"].index(configs["selected_month_ui"])
            self.comboBox_birthday_month.setCurrentIndex(month_index)
        except ValueError:
            pass

        self.gridLayout_groupbox.addWidget(self.comboBox_birthday_month, 4, 1, 1, 1)

        # Chọn size màn hình
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")
        self.label.setText("Size màn hình")
        self.gridLayout_groupbox.addWidget(self.label, 5, 0, 1, 1)

        self.comboBox_size_manhinh = QComboBox(self.groupBox)
        self.comboBox_size_manhinh.setObjectName(u"comboBox_size_manhinh")
        self.comboBox_size_manhinh.addItems([
            "Tháng 1", "Tháng 2", "Tháng 3", "Tháng 4", "Tháng 5", "Tháng 6",
            "Tháng 7", "Tháng 8", "Tháng 9", "Tháng 10", "Tháng 11", "Tháng 12"
        ])

        try:
            # Chọn tháng từ configs
            month_index = ["Tháng 1", "Tháng 2", "Tháng 3", "Tháng 4", "Tháng 5", "Tháng 6", "Tháng 7", "Tháng 8", "Tháng 9", "Tháng 10", "Tháng 11", "Tháng 12"].index(configs["selected_month_ui"])
            self.comboBox_size_manhinh.setCurrentIndex(month_index)
        except ValueError:
            pass

        self.gridLayout_groupbox.addWidget(self.comboBox_size_manhinh, 5, 1, 1, 1)










        # # Tháng sinh nhật birthday_month
        # self.label = QLabel(self.groupBox)
        # self.label.setObjectName(u"label")
        # self.label.setText("Tháng sinh nhật")
        # self.gridLayout_groupbox.addWidget(self.label, 4, 0, 1, 1)

        # self.lineEdit_birthday_month = QLineEdit(self.groupBox)
        # self.lineEdit_birthday_month.setObjectName(u"lineEdit_birthday_month")
        # try:
        #     self.lineEdit_birthday_month.setText(configs["birthday_month"])
        # except:
        #     pass
        # self.gridLayout_groupbox.addWidget(self.lineEdit_birthday_month, 4, 1, 1, 1)




        # Giao diện bên tay phải ở trên cùng
        self.groupBox1 = QGroupBox(self.centralwidget)
        self.groupBox1.setObjectName(u"groupBox1")
        self.groupBox1.setMinimumSize(QSize(0, 300))
        self.groupBox1.setMaximumSize(QSize(300, 16777215))
        self.groupBox1.setTitle("Cấu hình chạy")
        self.gridLayout.addWidget(self.groupBox1, 0, 1, 1, 1)

        self.gridLayout_groupbox1 = QGridLayout(self.groupBox1)
        self.gridLayout_groupbox1.setObjectName(u"gridLayout_groupbox1")

        # Danh sách profile
        self.label = QLabel(self.groupBox1)
        self.label.setObjectName(u"label")
        self.label.setText("Danh sách profile:")
        self.gridLayout_groupbox1.addWidget(self.label, 0, 0, 1, 1)

        self.plainTextEdit = QPlainTextEdit(self.groupBox1)
        self.plainTextEdit.setObjectName(u"plainTextEdit")
        try:
            self.plainTextEdit.setPlainText(configs["list_profile_id"])
        except:
            pass
        self.gridLayout_groupbox1.addWidget(self.plainTextEdit, 0, 1, 1, 1)

        # mail_domain
        self.label = QLabel(self.groupBox1)
        self.label.setObjectName(u"label")
        self.label.setText("Mail domain")
        self.gridLayout_groupbox1.addWidget(self.label, 1, 0, 1, 1)

        self.lineEdit_domain_ui = QLineEdit(self.groupBox)
        self.lineEdit_domain_ui.setObjectName(u"lineEdit_domain_ui")
        try:
            self.lineEdit_domain_ui.setText(configs["domain_ui"])
        except:
            pass
        self.gridLayout_groupbox1.addWidget(self.lineEdit_domain_ui, 1, 1, 1, 1)


        # password
        self.label = QLabel(self.groupBox1)
        self.label.setObjectName(u"label")
        self.label.setText("Mật Khẩu")
        self.gridLayout_groupbox1.addWidget(self.label, 2, 0, 1, 1)

        self.lineEdit_pass_ui = QLineEdit(self.groupBox)
        self.lineEdit_pass_ui.setObjectName(u"lineEdit_pass_ui")
        try:
            self.lineEdit_pass_ui.setText(configs["pass_ui"])
        except:
            pass
        self.gridLayout_groupbox1.addWidget(self.lineEdit_pass_ui, 2, 1, 1, 1)





        # set up nút chạy và dừng ở giữa
        self.pushButton_run = QPushButton(self.centralwidget)
        self.pushButton_run.setObjectName(u"pushButton_run")
        self.pushButton_run.setText("Chạy")
        self.gridLayout.addWidget(self.pushButton_run, 1, 0, 1, 1)

        self.pushButton_stop = QPushButton(self.centralwidget)
        self.pushButton_stop.setObjectName(u"pushButton_stop")
        self.pushButton_stop.setText("Dừng")
        self.gridLayout.addWidget(self.pushButton_stop, 1, 1, 1, 1)


        # set up phần tableWidget ở cuối để xem tình trạng hoạt động của tool
        self.tableWidget = QTableWidget(self.centralwidget)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setColumnCount(3)
        self.tableWidget.setHorizontalHeaderLabels(["STT", "email", "status"])
        # Set sao cho cột cuối cùng vừa khít với size giao diện
        # Điều chỉnh cho cột vừa khít với kích thước bảng
        self.tableWidget.horizontalHeader().setStretchLastSection(True)
        self.gridLayout.addWidget(self.tableWidget, 2, 0, 1, 2)

        self.setCentralWidget(self.centralwidget)
        QMetaObject.connectSlotsByName(self)

        # Kết nối
        self.pushButton_run.clicked.connect(self.run_ui)
        self.pushButton_stop.clicked.connect(self.stop_ui)
        

    def run_ui(self):

        list_profile_id = self.plainTextEdit.toPlainText()
        type_browser = self.comboBox_type_browser.currentText()
        api_key = self.lineEdit_api_browser.text()
        accs_path = self.lineEdit_path_browser.text()
        selected_month_ui = self.comboBox_birthday_month.currentText()

        domain_ui = self.lineEdit_domain_ui.text()
        pass_ui = self.lineEdit_pass_ui.text()
        size_manhinh_ui = self.comboBox_size_manhinh.currentText()
        configs = {
                    "type_browser": type_browser,
                    "api_key": api_key,
                    "list_profile_id": list_profile_id,
                    "accs_path":accs_path,
                    "selected_month_ui":selected_month_ui,
                    "domain_ui":domain_ui,
                    "pass_ui":pass_ui,
                    "size_manhinh_ui":size_manhinh_ui
                    }
        write_json(path="./configs.json", data=configs)

        self.list_thread = {}

        list_profile_id = list_profile_id.split("\n")
        # Đọc dữ liệu từ file Excel
        # excel_ui = pd.read_excel(r"C:\Users\HLC\Desktop\canhan\Pytuhoc\Data_Pytuhoc\data_checkoutsep_py.xlsx")  # Thêm đường dẫn đúng vào file Excel
        # Lấy dữ liệu từ cột FirstName
        # first_names_ui = excel_ui['FirstName']
        

        r = 0
        # Truyền giá trị của FirstName tại dòng r
        for i in range(len(list_profile_id)):
            # Truyền giá trị của FirstName tại dòng r
            # first_names_ui = excel_ui.loc[i, 'FirstName']  # Lấy giá trị từ cột FirstName tại dòng i
            # Tạo luồng
            self.list_thread["luồng thứ " + str(i)] = ThreadSep(
                                                                index_thread=i, 
                                                                id_profile=list_profile_id[i], 
                                                                type_browser=type_browser, 
                                                                api_key=api_key,
                                                                accs_path = accs_path,
                                                                birthday_month_thread=selected_month_ui,
                                                                domain_thread = domain_ui,
                                                                pass_thread = pass_ui,
                                                                size_manhinh_thread = size_manhinh_ui
                                                                )
            time.sleep(3)  # Tạo độ trễ 3 giây giữa các luồng
            # Khởi chạy
            self.list_thread["luồng thứ " + str(i)].start()
            self.list_thread["luồng thứ " + str(i)].signal_update.connect(self.update_row_table)
            # Tạo mới hàng vào bảng
            self.insert_row_table(data=[i, "", f"Đang khởi tạo trình duyệt của luồng {i}..."])
            r+=1
            # Quy trình cập nhật mật khẩu khi nhập vào ô Mật Khẩu trên giao diện
            # Nhập mật khẩu trên giao diện -> pass_ui (chuyển nhờ self.lineEdit_pass_ui.text()) -) pass_thread (nhờ ThreadSep) -> self.pass_thread -> pass_Sep -> self.pass_Sep -> matkhau
            # Tương tự nhập mail domain trên giao diên-> domain_ui (nhờ self.lineEdit_domain_ui.text()) -> domain_thread (ThreadSep) -> self.domain_thread -> domain_sep -> self.domain_sep -> domain_nhap

    def stop_ui(self):
        for thread in self.list_thread :
            self.list_thread[thread].stop()

    def insert_row_table(self, data):
        # Tạo 1 hàng mới vào table
        # Lấy số lượng hàng hiện tại
        row_position = self.tableWidget.rowCount()
        # Tạo một hàng mới ở vị trí cuối
        self.tableWidget.insertRow(row_position)
        # Thêm giá trị vào hàng vừa tạo
        self.tableWidget.setItem(row_position, 0, QTableWidgetItem(str(data[0])))    
        self.tableWidget.setItem(row_position, 1, QTableWidgetItem(str(data[1])))   
        self.tableWidget.setItem(row_position, 2, QTableWidgetItem(str(data[2])))   
    
    def update_row_table(self, index_row, data):
        self.tableWidget.setItem(index_row, 0, QTableWidgetItem(str(data[0])))    
        self.tableWidget.setItem(index_row, 1, QTableWidgetItem(str(data[1])))   
        self.tableWidget.setItem(index_row, 2, QTableWidgetItem(str(data[2])))   


if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    ui = Ui_MainWindow()
    ui.show()
    sys.exit(app.exec_())