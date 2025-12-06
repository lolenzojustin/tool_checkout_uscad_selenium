1. Tạo môi trường ảo
   python -m venv tenmoitruongao

"C:\Users\HLC\.gologin\browser\orbita-browser-134\chrome.exe" ---user-data-dir="C:\Users\HLC\Desktop\Python\tucodePython\Buoi3\profile_gologin_test"\685a445724da82ec13a0ae78 --donut-pie=undefined --webrtc-ip-handling-policy=default_public_interface_only --component-updater=fast-update,initial-delay=0.1 --disable-features=PrintCompositorLPAC --font-masking-mode=2 --restore-last-session --lang=vi-VN --disable-encryption --flag-switches-begin --flag-switches-end" --user-data-dir="C:\Users\HLC\AppData\Local\Chromium\User Data" --flag-switches-begin --flag-switches-end --remote-debugging-port=8888
"C:\Users\HLC\.gologin\browser\orbita-browser-134\chrome.exe" --user-data-dir="C:\Users\HLC\AppData\Local\Temp\GoLogin\profiles\685a445724da82ec13a0ae78" --donut-pie=undefined --webrtc-ip-handling-policy=default_public_interface_only --component-updater=fast-update,initial-delay=0.1 --disable-features=PrintCompositorLPAC --font-masking-mode=2 --restore-last-session --lang=vi-VN --disable-encryption --flag-switches-begin --flag-switches-end --remote-debugging-port=8888
"C:\Users\HLC\.gologin\browser\orbita-browser-134\chrome.exe" --user-data-dir="C:\Users\HLC\AppData\Local\Temp\GoLogin\profiles\686be3db84a13b7d95df6f66" --donut-pie=undefined --webrtc-ip-handling-policy=default_public_interface_only --component-updater=fast-update,initial-delay=0.1 --disable-features=PrintCompositorLPAC --font-masking-mode=2 --restore-last-session --lang=vi-VN --disable-encryption --flag-switches-begin --flag-switches-end

đa luồng

- có scrips để chạy mỗi luồng
- có một nơi để chứa đồng thời các luồng

giao dien

- cài đặt pyqt6,pyside6,pyside6-designer
- luu ra file gui.ui
- chuyển file gui.ui sang file python
  pyside6-uic gui.ui -o ui_main.py
  chuyển từ file gui.ui sang file python là ui_main_py

<!-- Cách lưu lại config trên giao diện-->
- Mỗi lần nhấn chạy -> lưu configs vào file configs.json
- Mỗi Lần mở lại -> Mo

<!-- Quy trình luồng->
Biết index luồng
=> Tạo luồng thứ index đó
=> Luồng đó nhận 4 thông tin (index của luồng, id_profile cần mở, loại trình duyệt, api)
=> Luồng đó sẽ được khởi chạy: 
  - có phương tiện để gửi tín hiệu (tạo bởi class Signal) tên là signal_update 
  - luồng đó sẽ chạy hàm run() 
    + hàm run gửi các tín hiệu bởi signal_update, gửi 2 thứ:
      index của luồng để biết dữ liệu cần phải update vào hàng nào và data cần update 
    + khởi tạo class Sep và chạy hàm login
=> Ở giao diện chính (luồng chính) sẽ nhận tín hiệu từ signal_update
=> Tín hiệu nhận được sẽ kết nối đến hàm update_row_table
=> Vì Tín hiệu gửi 2 thứ nên hàm update_row_table cũng nhận 2 thứ
=> Hàm update_row_table nhận được index_row (index luồng) và data cần update
