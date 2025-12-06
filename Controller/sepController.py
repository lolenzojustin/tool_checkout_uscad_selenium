from Controller.sepBrowserController import *
from utils import *
import random
import os
import gspread
import pandas as pd  # Thêm pandas để đọc file Excel
import math
# self.driver.set_page_load_timeout(60)
        
#         self.driver.refresh()
#         time.sleep(2)
#         self.driver.get("https://www.facebook.com/")
#         self.do_sendkeys(by_located=(By.ID, "email"),timeout=100,text="123432423")
#         self.do_sendkeys(by_located=(By.XPATH, "//input[@type = 'password']"),timeout=100,text="thang@123")
# excel_nhap = pd.read_excel(r"C:\Users\HLC\Desktop\canhan\Pytuhoc\Data_Pytuhoc\data_checkoutsep_py.xlsx")  # Thêm đường dẫn đúng vào file Excel
# first_names_ui = excel_nhap.loc[r_ui, 'FirstName']  # Lấy giá trị từ cột FirstName tại dòng i
class Sep(SepBrowser):
    def __init__(self, type_browser, position, api_key, path_folder_profile, id_profile,birthday_month_sep,domain_sep,pass_Sep,size_manhinh_Sep) -> None:
        super().__init__(type_browser = type_browser, position=position, api_key=api_key, path_folder_profile=path_folder_profile, id_profile=id_profile)
        self.pass_Sep = pass_Sep
        self.domain_sep = domain_sep
        self.birthday_month_sep = birthday_month_sep
        self.size_manhinh_Sep = size_manhinh_Sep
        # self.do_click(by_located=(By.XPATH,"//button[@data-at='hihi']"), timeout=99999)

    def register(self):
        # warm-up sau khi khởi tạo driver
        WebDriverWait(self.driver, 10).until(
            lambda d: d.execute_script("return document.readyState") in ("interactive", "complete")
        )

        self.driver.get("about:blank")
        WebDriverWait(self.driver, 10).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )

        self.driver.get("https://www.google.com/")
        WebDriverWait(self.driver, 20).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
        # đoạn code để làm nóng driver trước khi chạy
        
        # Đọc dữ liệu từ file Excel
        excel_ui = pd.read_excel(r"C:\Users\HLC\Desktop\canhan\Pytuhoc\Data_Pytuhoc\data_checkoutsep_py.xlsx")
        # Lấy chỉ số dòng đầu tiên mà TrangThai == 'F'
        dong = excel_ui[excel_ui['TrangThai'] == 'F'].index[0]
        print("dong là dong là:",dong)

        # Lấy giá trị FirstName từ dòng này
        first_name = excel_ui.loc[dong, 'FirstName']
        print("first_name là:",first_name)
        # Lấy giá trị last_name từ dòng này
        last_name = excel_ui.loc[dong, 'LastName']
        print("LastName là:",last_name)
        # lấy email|pass từ dòng này
        email_pass = excel_ui.loc[dong, 'Acc']
        email = email_pass.split('|')[0]
        password = email_pass.split('|')[1]
        Link_Items = excel_ui.loc[dong, 'Link_Items']
        items = Link_Items.split('|')
        Gift1_Gift2 = excel_ui.loc[dong, 'Gift1_Gift2']
        data_gift = Gift1_Gift2.split('|')
        Gift1 = data_gift[0]
        Pin1 = data_gift[1]
        print("Gift1 là",Gift1)
        print("Pin1 là",Pin1)
        if len(data_gift) > 2:  # Kiểm tra xem data_gift có ít nhất 3 phần tử không
            Gift2 = data_gift[2]
            print("Gift2 là",Gift2)
        if len(data_gift) > 3:  # Kiểm tra xem data_gift có ít nhất 4 phần tử không
            Pin2 = data_gift[3]
            print("Pin2 là",Pin2)
        Promo_code = excel_ui.loc[dong, 'Promo_code']
        Promo_code_split = Promo_code.split('|')
        if len(Promo_code_split) == 1: 
            Promo_code_1 = Promo_code_split[0]
            print("Promo_code_1 là:",Promo_code_1)
        if len(Promo_code_split) > 1: 
            Promo_code_1 = Promo_code_split[0]
            print("Promo_code_1 là:",Promo_code_1)
            Promo_code_2 = Promo_code_split[1]
            print("Promo_code_2 là:",Promo_code_2)
        Phone = excel_ui.loc[dong, 'Phone']
        FirstName = excel_ui.loc[dong, 'FirstName']
        LastName = excel_ui.loc[dong, 'LastName']
        Address1 = excel_ui.loc[dong, 'Address1']
        Address2_value = excel_ui.loc[dong, 'Address2']
        Address2 = '' if pd.isna(Address2_value) else Address2_value
        ZipCode =  excel_ui.loc[dong, 'ZipCode']
        
        Reward = excel_ui.loc[dong, 'Reward']
        Samples1 = excel_ui.loc[dong, 'Samples1']
        Samples2 = excel_ui.loc[dong, 'Samples2']
        Qua_sinhnhat = excel_ui.loc[dong, 'Qua_sinhnhat']

        # Cập nhật TrangThai thành 'T' sau khi lấy giá trị FirstName
        excel_ui.loc[dong, 'TrangThai'] = 'T'
        # Lưu lại DataFrame vào file Excel
        excel_ui.to_excel(r"C:\Users\HLC\Desktop\canhan\Pytuhoc\Data_Pytuhoc\data_checkoutsep_py.xlsx", index=False)
        print("đã chuyển F thành T")

        # excel_nhap = pd.read_excel(r"C:\Users\HLC\Desktop\canhan\Pytuhoc\Data_Pytuhoc\data_checkoutsep_py.xlsx")  # Thêm đường dẫn đúng vào file Excel
        # first_names_nhap = excel_nhap.loc[r_nhap, 'FirstName']  # Lấy giá trị từ cột FirstName tại dòng i
        matkhau  = self.pass_Sep
        domain_nhap = self.domain_sep
        birthday_month_nhap = self.birthday_month_sep
        size_manhinh_nhap = self.size_manhinh_Sep

        # Danh sách các số từ 1 đến 30 dưới dạng chuỗi
        days = [str(i) for i in range(1, 30)]
        # Chọn ngẫu nhiên một số trong danh sách
        random_day = random.choice(days)


        # Sripts bắt đầu
        self.driver.get("https://www.topcashback.com/emailauthentication/?g=VzR4L1lZeCtKajY2RXZ0WFA2VlBzWjVkcVVCYmM1dUxHTit4ZURZU0JXVXZFUnhpQUs4Y29BPT0%3d&u=S283UzNsVTZIdlB3TU96UDJHbUtCcjNQWXJsaXZTeVBnNUptSlBhb3NLTT0%3d&wl=1&utm_source=ACEEmail9&utm_medium=email&utm_campaign=TCB%20Account%20Emails")
        time.sleep(3)
        self.do_sendkeys(by_located=(By.XPATH, "//input[@placeholder='Search Retailer | e.g. adidas']"), timeout=5, text="sephora")
        time.sleep(3)
        self.do_click(by_located=(By.XPATH,"//input[@title='Search']"), timeout=10)
        time.sleep(3)
        self.do_click(by_located=(By.XPATH,"//a[@href=\"/sephora\"]"), timeout=10)
        time.sleep(3)
        self.do_click(by_located=(By.ID, "cashback-button"), timeout=10)
        time.sleep(2)
        # Lấy tất cả window handles
        all_tabs = self.driver.window_handles
        time.sleep(2)
        # Chuyển sang tab cuối cùng (tab mới mở)
        self.driver.switch_to.window(all_tabs[-1])
        time.sleep(2)
        # self.driver.get("https://www.sephora.com/profile/MyAccount/Orders")
        # if self.check_text("This site does not ship to your country.",3):
        #     self.do_click(by_located=(By.XPATH,"//button[@data-at='modal_close']"), timeout=10)
        #     print("đã tắt thông báo")
        self.do_click(by_located=(By.XPATH,"//button[@data-at='modal_close']"), timeout=10)
        time.sleep(3)
        self.do_click(by_located=(By.XPATH,"//button[@data-at='account_btn']"), timeout=10)
        time.sleep(3)
        self.driver.get("https://www.sephora.com/profile/MyAccount/Orders")
        # self.do_click(by_located=(By.XPATH,"//button[@data-at='sign_in_menu']"), timeout=10)
        # self.do_click_text(by_located=(By.XPATH,"//*[contains(text(),'Sign In')]"), timeout=3)
        if self.check_text("This site does not ship to your country.",3):
            self.do_click(by_located=(By.XPATH,"//button[@data-at='modal_close']"), timeout=10)
            print("đã tắt thông báo")
        time.sleep(3)
        # self.driver.refresh()
        time.sleep(2)
        self.do_sendkeys_slow(by_located=(By.ID, "signin_username"), timeout=10, text=email)
        print("email là: ",email) 
        self.do_sendkeys_slow(by_located=(By.ID, "signin_password"), timeout=10, text=password)
        self.wait_for_page_load
        time.sleep(1)
        # self.wait_try_click(by_located=(By.XPATH,"//*[@data-at='stay_signed_in_label']"), timeout=10)
        self.do_click(by_located=(By.XPATH,"//*[@data-at='stay_signed_in_label']"), timeout=10)
        self.wait_for_page_load
        time.sleep(2)
        self.do_click(by_located=(By.XPATH,"//button[@data-at='sign_in_button']"), timeout=10)
        self.wait_for_page_load
        time.sleep(2)
        self.wait_for_page_load
        time.sleep(2)
        self.do_click(by_located=(By.XPATH,"//button[@data-at='modal_close']"), timeout=10)
        time.sleep(2)
        self.reload_page()
        self.wait_for_page_load
        time.sleep(3)
        print("items là: ",items)
        for item in items:
            try:
                # driver.get(item)  # Điều hướng đến URL của item
                self.reload_page()
                time.sleep(1)
                # self.do_click(by_located=(By.ID, "site_search_input"), timeout=10)
                # # self.waitTryDeleteAndSendKeySelenium(by_located=(By.XPATH, "//input[@id='site_search_input']"), timeout=10, text=item)
                # self.do_sendkeys(by_located=(By.ID, "site_search_input"), timeout=10, text=item)
                print("item là:",item)
                self.driver.get(item)
                self.wait_for_page_load
                time.sleep(2)
                self.do_sendkeys(by_located=(By.ID, "site_search_input"), timeout=10, text=Keys.ENTER)
                self.wait_for_page_load
                time.sleep(3)
                self.do_click(by_located=(By.XPATH, "//button[@data-at='add_to_basket_btn_small_view']"), timeout=10)
                self.wait_for_page_load
                time.sleep(3)
                # Kiểm tra xem bảng đăng nhập có hiển thị không
                # if ChromeHelpers.isElementPresent(driver, By.XPATH, "//*[contains(text(),'Sign in or create an account to enjoy')]"):
                #     ChromeHelpers.waitTryDeleteAndSendKeySelenium(driver, By.XPATH, "//input[@id='signin_username']", 5, user2)
                #     ChromeHelpers.waitTrySendKeySelenium(driver, By.XPATH, "//input[@id='signin_password']", 5, 2, pass2)
                #     ChromeHelpers.waitTryClickSelenium(driver, By.XPATH, "//*[@data-at='stay_signed_in_label']", 8, 2)
                #     ChromeHelpers.waitTryClickSelenium(driver, By.XPATH, "//button[@data-at=\"sign_in_button\"]", 3, 2)
                #     ChromeHelpers.WaitForPageLoad(driver)
                #     time.sleep(2)

                # time.sleep(1)
                # ChromeHelpers.waitTryClickScrollSelenium(driver, By.XPATH, "//*[text()='Add to Basket']", 4, 2)
                # time.sleep(1)
                # time.sleep(1)
                # ChromeHelpers.waitTryClickSelenium(driver, By.XPATH, "//button[@data-at='modal_close']", 4, 2)
                # ChromeHelpers.WaitForPageLoad(driver)
                # time.sleep(1)
                
            finally:
                # Có thể thêm các thao tác cần thiết trong khối finally nếu có
                pass
        


        print("quà sinh nhật là: ",Qua_sinhnhat)
        # if not self.is_null_or_empty(Qua_sinhnhat):
        #     self.driver.get(Qua_sinhnhat)
        #     print("quà sinh nhật là: ",Qua_sinhnhat)
        # time.sleep(5)
        if Qua_sinhnhat and not isinstance(Qua_sinhnhat, float) or not math.isnan(Qua_sinhnhat):
            self.driver.get(Qua_sinhnhat)
            print("Quà sinh nhật là: ", Qua_sinhnhat)
            self.wait_try_click_scroll_selenium(by=(By.XPATH, "//*[text()='Add to Basket']"), timeout=8)
        time.sleep(5)

        if self.check_text("This site does not ship to your country.",3):
            self.do_click(by_located=(By.XPATH,"//button[@data-at='modal_close']"), timeout=10)
            print("đã tắt thông báo")
        time.sleep(3)
        # self.driver.get("https://www.sephora.com/basket")

        # if self.check_text("Sign in or create an account to enjoy ",3):
        #     self.do_sendkeys_slow(by_located=(By.ID, "signin_password"), timeout=10, text=password)
        #     self.do_click(by_located=(By.XPATH,"//*[@data-at='stay_signed_in_label']"), timeout=10)
        #     self.wait_for_page_load
        #     time.sleep(2)
        #     self.do_click(by_located=(By.XPATH,"//button[@data-at='sign_in_button']"), timeout=10)
            
    
        # self.wait_for_page_load


        self.driver.get("https://www.sephora.com/basket")
        if self.check_text("Sign in or create an account to enjoy ",3):
            self.do_sendkeys_slow(by_located=(By.ID, "signin_password"), timeout=10, text=password)
            self.do_click(by_located=(By.XPATH,"//*[@data-at='stay_signed_in_label']"), timeout=10)
            # self.wait_for_page_load
            time.sleep(3)
            self.do_click(by_located=(By.XPATH,"//button[@data-at='sign_in_button']"), timeout=10)
        time.sleep(3)
        if self.check_text("This site does not ship to your country.",3):
            self.do_click(by_located=(By.XPATH,"//button[@data-at='modal_close']"), timeout=10)
            print("đã tắt thông báo")
        self.wait_try_click_scroll_selenium(by=(By.XPATH, "//*[text()='Add up to 2 Free Samples']"), timeout=8)        
        time.sleep(6)
        self.wait_try_click_scroll_selenium3(by=(By.XPATH, f"//*[contains(@aria-label,'{Samples1.strip()}')]//button[text()='Add']"), timeout=8)
        time.sleep(2)
        self.wait_try_click_scroll_selenium3(by=(By.XPATH, f"//*[contains(@aria-label,'{Samples2.strip()}')]//button[text()='Add']"), timeout=8)
        time.sleep(2)
        self.do_click(by_located=(By.XPATH,"//button[@data-at='modal_close']"), timeout=3)
        if len(Promo_code_split) == 1:
            self.do_sendkeys(by_located=(By.ID, "promoInput"), timeout=10, text=Promo_code_1)
            time.sleep(2)
            self.do_sendkeys(by_located=(By.ID, "promoInput"), timeout=10, text=Keys.ENTER)
            time.sleep(2)
        if len(Promo_code_split) > 1:
            self.do_sendkeys(by_located=(By.ID, "promoInput"), timeout=10, text=Promo_code_1)
            time.sleep(2)
            self.do_sendkeys(by_located=(By.ID, "promoInput"), timeout=10, text=Keys.ENTER)
            time.sleep(2)
            self.wait_try_click((By.XPATH, f"//*[contains(text(), '{Promo_code_2.strip()}')]/ancestor::div[@data-at='promo_item']//button[text()='Add']"), 3)
            print("đã add Promo_code_2",Promo_code_2)
            time.sleep(2)
            self.do_click(by_located=(By.XPATH,"//button[@data-at='done_button']"), timeout=10)
            time.sleep(2)
        # if self.check_text("Sign in or create an account to enjoy ",3):
        #     self.do_sendkeys_slow(by_located=(By.ID, "signin_password"), timeout=10, text=password)
        #     self.do_click(by_located=(By.XPATH,"//*[@data-at='stay_signed_in_label']"), timeout=10)
        #     # self.wait_for_page_load
        #     time.sleep(3)
        #     self.do_click(by_located=(By.XPATH,"//button[@data-at='sign_in_button']"), timeout=10)
        time.sleep(4)
        print("Reward là: ",Reward)
        if Reward and not isinstance(Reward, float) or not math.isnan(Reward):
            self.driver.get("https://www.sephora.com/rewards")
            print("Reward là: ",Reward)
            rewards = Reward.split("|")  # Phân tách quà tặng từ dấu "|"
            for reward in rewards:
                try:
                    self.wait_for_page_load
                    time.sleep(1)
                    print("reward nhỏ là: ",reward)
                    print("rewards nhỏ nhiều là: ",rewards)
                    # Tìm và thêm phần thưởng
                    # self.wait_try_click_scroll_selenium2(by=(By.XPATH, f"//*[starts-with(@aria-label,'{reward.strip()}')]//button[text()='Add']"), timeout=8)
                    self.wait_try_click_scroll_selenium3(by=(By.XPATH, f"//*[contains(@aria-label,'{reward.strip()}')]//button[text()='Add']"), timeout=8)
                    # self.do_click(by_located=(By.XPATH,"//button[@data-at='modal_close']"), timeout=3)
                    time.sleep(4)

                    # Truy cập lại trang rewards
                    # self.driver.get("https://www.sephora.com/rewards")
                    # self.wait_for_page_load
                    time.sleep(1)
                    # self.reload_page()Ư
                    # self.wait_for_page_load
                    time.sleep(2)
                finally:
                    # Đoạn này có thể dùng để xử lý các lỗi hoặc thực hiện các tác vụ cuối cùng (nếu cần)
                    pass
        # if self.check_text("Sign in or create an account to enjoy ",3):
        #     self.do_sendkeys_slow(by_located=(By.ID, "signin_password"), timeout=10, text=password)
        #     self.do_click(by_located=(By.XPATH,"//*[@data-at='stay_signed_in_label']"), timeout=10)
        #     # self.wait_for_page_load
        #     time.sleep(3)
        #     self.do_click(by_located=(By.XPATH,"//button[@data-at='sign_in_button']"), timeout=10)
        time.sleep(2)   
        self.driver.get("https://www.sephora.com/checkout/shipping")
        time.sleep(4)
        # self.wait_try_click_scroll_selenium(by=(By.XPATH, "//*[text()='Shipping Address']"), timeout=8)
        self.do_click_text(by_located=(By.XPATH,"//*[contains(text(),'Shipping Address')]"), timeout=3)
        time.sleep(2)
        self.do_click_text(by_located=(By.XPATH,"//*[contains(text(),'Add shipping address')]"), timeout=3)
        # self.wait_try_click_scroll_selenium(by=(By.XPATH, "//*[text()='Add shipping address']"), timeout=3)
        time.sleep(2)
        self.do_sendkeys(by_located=(By.XPATH,"//input[@data-at = 'first_name_input']"), timeout=4, text=FirstName)
        time.sleep(2)
        self.do_sendkeys(by_located=(By.XPATH,"//input[@data-at = 'last_name_input']"), timeout=4, text=LastName)
        time.sleep(2)
        self.do_sendkeys(by_located=(By.XPATH,"//input[@data-at = 'phone_number_input']"), timeout=4, text=Phone)
        time.sleep(2)
        self.do_sendkeys(by_located=(By.XPATH,"//input[@data-at = 'zip_postal_code_input']"), timeout=4, text=ZipCode)
        time.sleep(2)
        self.do_sendkeys(by_located=(By.XPATH,"//input[@data-at = 'street_address_input']"), timeout=4, text=Address1)
        time.sleep(2)
        # self.do_click(by_located=(By.XPATH,"//button[@aria-controls='address2_section']"), timeout=4)
        time.sleep(2)
        self.do_sendkeys(by_located=(By.XPATH,"//input[@data-at = 'address_line_2']"), timeout=4, text=Address2)
        print("Address2 là:",Address2)
        print("Address2_value là:",Address2_value)
        time.sleep(2)
        self.do_click_text(by_located=(By.XPATH,"//*[contains(text(),'Set as default shipping address')]"), timeout=4)
        time.sleep(2)
        # self.do_click(by_located=(By.ID, "avs_input"), timeout=4) 
        time.sleep(2)
        # self.do_click(by_located=(By.XPATH,"//button[@data-at='save_continue_btn]"), timeout=4)
        self.do_click_text(by_located=(By.XPATH,"//*[contains(text(),'Save & Continue')]"), timeout=4)
        time.sleep(6) 
        if self.check_text("System has detected that the same address had been saved recently.",3):
            self.do_sendkeys(by_located=(By.XPATH,"//input[@data-at = 'first_name_input']"), timeout=4, text=FirstName)
            time.sleep(2)
            self.do_click(by_located=(By.XPATH,"//button[@data-at='save_continue_btn']"), timeout=3)
            time.sleep(2)
            self.do_click_text(by_located=(By.XPATH,"//*[contains(text(),'Save & Continue')]"), timeout=4)
            print("cùng địa chỉ nên thay tên firstname")
        time.sleep(4)
        if self.check_text("Please double-check your address",3):
            self.do_click(by_located=(By.XPATH,"//button[@data-at='modal_close']"), timeout=3)
            print("đợi tắt Please double-check your address ")
            time.sleep(2)
        print("Bỏ qua Please double-check your address ")
        time.sleep(3)
        self.wait_try_click_scroll_selenium(by=(By.XPATH, "//*[text()='Add gift card']"), timeout=8)
        time.sleep(3)
        self.do_sendkeys(by_located=(By.ID, "editGiftCardNumber"), timeout=10, text=Gift1)
        time.sleep(2)
        self.do_sendkeys(by_located=(By.ID, "editGiftCardPinNumber"), timeout=10, text=Pin1)
        time.sleep(2)
        self.do_click(by_located=(By.XPATH,"//button[@data-at='gc_apply_btn']"), timeout=3)
        time.sleep(2)
        if len(data_gift)>3:
            if self.check_text("The Gift Card you have entered has $0.00 value.",3):
                self.do_click(by_located=(By.XPATH,"//button[@data-at='modal_close']"), timeout=3)
                time.sleep(2)
                self.do_clear_text(by_located=(By.ID, "editGiftCardNumber"), timeout=10)
                time.sleep(2)
                self.do_sendkeys(by_located=(By.ID, "editGiftCardNumber"), timeout=10, text=Gift2)
                print("Gift2 là",Gift2)
                time.sleep(2)
                self.do_clear_text(by_located=(By.ID, "editGiftCardPinNumber"), timeout=10)
                time.sleep(2)
                self.do_sendkeys(by_located=(By.ID, "editGiftCardPinNumber"), timeout=10, text=Pin2)
                print("Pin2 là",Pin2)
                time.sleep(2)
                self.do_click(by_located=(By.XPATH,"//button[@data-at='gc_apply_btn']"), timeout=3)
                time.sleep(2)
                print("add gc2 ở The Gift Card you have entered has $0.00 value")
                print("add gc 2 ở trường hợp 1")            
            elif self.check_text("Your Gift Card credit is less than the order total. Please add another payment method.",3):
                self.do_click_text(by_located=(By.XPATH,"//*[contains(text(),'Add gift card')]"), timeout=4)
                time.sleep(2)
                self.do_clear_text(by_located=(By.ID, "editGiftCardNumber"), timeout=10)
                time.sleep(2)
                self.do_sendkeys(by_located=(By.ID, "editGiftCardNumber"), timeout=10, text=Gift2)
                print("Gift2 là",Gift2)
                time.sleep(2)
                self.do_clear_text(by_located=(By.ID, "editGiftCardPinNumber"), timeout=10)
                time.sleep(2)
                self.do_sendkeys(by_located=(By.ID, "editGiftCardPinNumber"), timeout=10, text=Pin2)
                print("Pin2 là",Pin2)
                time.sleep(2)
                self.do_click(by_located=(By.XPATH,"//button[@data-at='gc_apply_btn']"), timeout=3)
                time.sleep(2)
                print("add gc 2 ở Your Gift Card credit is less than the order total.")
                print("add gc 2 ở trường hợp 2")    
            else:
                self.do_click_text(by_located=(By.XPATH,"//*[contains(text(),'Add gift card')]"), timeout=4)
                time.sleep(2)
                self.do_sendkeys(by_located=(By.ID, "editGiftCardNumber"), timeout=10, text=Gift2)
                time.sleep(2)
                print("Gift2 là",Gift2)
                self.do_sendkeys(by_located=(By.ID, "editGiftCardPinNumber"), timeout=10, text=Pin2)
                time.sleep(2)
                print("Pin2 là",Pin2)
                self.do_click(by_located=(By.XPATH,"//button[@data-at='gc_apply_btn']"), timeout=3)
                time.sleep(2)
                print("add gc 2 ở data_gift")
                print("add gc 2 ở trường hợp 3")    
        time.sleep(1000)
   

        self.select_value2(by_located=(By.ID, "biRegDay"), value=random_day,timeout=3)
        time.sleep(1)
        print("random_day là:",random_day)


    def logout(self):
        self.driver.get("https://www.google.com/")
        print("đã logout")


        # self.do_click(by_located=(By.XPATH,"//button[@data-at='account_btn']"), timeout=5)
        # # self.do_click(by_located=(By.ID,"account_drop_trigger"), timeout=3)
        # print("đã bấm trigger")
        # self.do_click_js(by_located=(By.XPATH,"//button[@data-at='sign_out_button']"), timeout=3)
        # time.sleep(2)
        # pass
# đánh dấu