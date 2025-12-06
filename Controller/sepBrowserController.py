from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Controller.GologinController import Gologin
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
from utils import*
import subprocess
import selenium
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
class SepBrowser:
    def __init__(self, type_browser, position, api_key, path_folder_profile, id_profile) -> None:
        # Điều khiển trình duyệt nào? ở đâu?
        options = webdriver.ChromeOptions()
        # ⚡ Thêm dòng này để đổi chiến lược load pageLoadStrategy="eager" → Selenium coi trang đã “xong” ngay khi DOM content được load (không cần chờ ảnh, CSS, JS).
        options.set_capability("pageLoadStrategy", "eager")
        # options.add_argument("--window-size=600,600")
        # options.add_argument("--mute-audio")
        # options.add_argument("--disable-notifications")
        if type_browser == "Gologin":

            g = Gologin(api_key=api_key,
                    path_folder_profile=path_folder_profile,
                    position=position)
            # # Bước 1: Tạo
            # id = g.create_profile()
            # time.sleep(1)
            # # Bước 2: Mở để gologin tự tạo thư mục profile
            # # Bước 3: Copy thư mục vừa tạo về máy mình
            port = g.open_profile(id_profile=id_profile)
            time.sleep(1)

            # # Bước 4: Đóng trình duyệt
            # g.stop_profile(id_profile=id)

            # # Bước 5: Xóa profile trên sever gologin
            # g.delete_profile(id_profile=id)

            # # Bước 6: Mở lại trình duyệt từ đường dẫn profile vừa copy ở port xxx (subprocess)
            # path_profile_id = os.path.join(g.path_folder_profile,id)

            # port = g.re_open_profile(path_profile=path_profile_id )

            options.add_experimental_option("debuggerAddress", f"127.0.0.1:{port}")

            # Chỉ định phiên bản chromedriver cần chạy

            service = Service(executable_path="./chromedriver/134.exe")

            # Lấy cái gì để điều khiển

            self.driver = webdriver.Chrome(options=options, service=service)

        elif type_browser == "Chrome":
            port = 8000 + int(position) + 5
            path_profile_id = os.path.join(path_folder_profile, id_profile)
            options.add_argument(f"--user-data-dir={path_profile_id}")
            options.add_argument(f"--remote-debugging-port={port}")

            self.driver = webdriver.Chrome(options=options)

        pos = get_pos(position=position)
        self.driver.set_window_size(500,900)
        self.driver.set_window_position(pos[0], pos[1])
        

    def do_click(self, by_located, timeout):
        try:
            WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(by_located)).click()
            return True
        except:
            return False
    def do_click_js(self, by_located, timeout):
        try:
            e = WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(by_located))
            self.driver.execute_script("arguments[0].click();",e)
            return True
        except:
            return False
    def do_sendkeys(self, by_located, timeout, text):
        try:
            WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(by_located)).send_keys(text)
            return True
        except:
            return False

    def check_text(self, text, timeout):
        for i in range(timeout):
            if text in self.driver.find_element(By.TAG_NAME, "body").text:
                return True
            else:
                time.sleep(1)
        return False
    def click_by_text(self, text, timeout):
        elements = WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located((By.XPATH, f"//*[contains(text(), '{text}')]"))
        )
        for el in elements:
            if el.text.strip() == text:
                el.click()
                return True
        return False
    def do_sendkeys_slow(self, by_located, timeout, text):
        try:
            for t in text:
                WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(by_located)).send_keys(t)
                time.sleep(random.choice([0.01, 0.02, 0.03, 0.04, 0.05, 0.07, 0.2, 0.3, 0.5]))
            return True
        except:
            return False
    def select_value(driver, by, value, timeout=4):
        try:
            element = WebDriverWait(driver, timeout).until(EC.presence_of_element_located(by))
            select = Select(element)
            select.select_by_value(value)
            return True
        except Exception as e:
            print(f"Select error: {e}")
            return False
    def select_value2(self, by_located, value, timeout=4):
        try:
            # Chờ đến khi phần tử select có thể tương tác được
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(by_located)
            )
            
            # Tạo đối tượng Select từ phần tử <select>
            select = Select(element)
            
            # Chọn giá trị theo value
            select.select_by_value(value)
            return True
        except Exception as e:
            print(f"Select error: {e}")
            return False
    def wait_try_click(self, by_located, timeout):
        try:
            # Chờ phần tử có mặt trong thời gian timeout và sau đó click vào nó
            WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(by_located))
            self.driver.find_element(*by_located).click()
            return True
        except:
            return False
    def wait_for_page_load(self):
        # """
        # Function to wait for the page to fully load in Selenium.
        # """
        for index in range(90):
            try:
                ready_state = self.driver.execute_script("return document.readyState")
                if ready_state == "complete":
                    break
                time.sleep(1)  # Wait for 1 second before checking again
            except Exception as e:
                print(f"Error: {e}")
                break
    def reload_page(self):
        # Reload the page by simulating a refresh
        self.driver.refresh()

        # Wait for the page to fully load after refreshing
        index = 90
        while self.driver.execute_script("return document.readyState") != "complete" and index > 0:
            index -= 1
            time.sleep(1)  # Wait for 1 second before checking again
    def waitTryDeleteAndSendKeySelenium(self, by, timeoutAwait, key):
        # Tìm kiếm phần tử trong khoảng thời gian timeoutAwait
        element = None
        start_time = time.time()
        
        # Chờ cho đến khi tìm thấy phần tử hoặc hết thời gian chờ
        while time.time() - start_time < timeoutAwait:
            try:
                element = self.driver.find_element(by)
                break  # Nếu tìm thấy phần tử, thoát khỏi vòng lặp
            except NoSuchElementException:
                time.sleep(0.5)  # Nếu không tìm thấy phần tử, tiếp tục chờ

        if element is not None:
            # Xóa nội dung của phần tử (Ctrl + A rồi Backspace)
            element.send_keys(Keys.CONTROL + 'a')  # Chọn tất cả văn bản
            element.send_keys(Keys.BACKSPACE)      # Xóa văn bản đã chọn
            # Gửi phím được chỉ định
            element.send_keys(key)
            return True  # Nếu thành công, trả về True
        
        return False  # Nếu không tìm thấy phần tử, trả về False
    def do_click_text(self, by_located, timeout):
        start_time = time.time()
        while time.time() - start_time < timeout:
            try:
                element = self.driver.find_element(*by_located)
                element.click()  # Click vào phần tử
                return True
            except Exception:
                time.sleep(0.5)
        return False
    def is_null_or_empty(self, value):
        if value is not None:
            return len(value) == 0
        return True
    def wait_try_click_scroll_selenium(self, by, timeout):
        for i in range(timeout):
            try:
                # Thử tìm phần tử
                element = WebDriverWait(self.driver, timeout).until(
                    EC.presence_of_element_located(by)
                )
                if element:
                    try:
                        # Nếu phần tử tìm thấy, click vào nó
                        element.click()
                        return True
                    except:
                        pass
            except:
                pass

            # Nếu không tìm thấy phần tử hoặc click không thành công, cuộn trang xuống và chờ
            try:
                action = ActionChains(self.driver)
                action.send_keys(Keys.PAGE_DOWN).perform()
            except:
                pass

            time.sleep(0.6)
        
        return False
    def wait_try_click_scroll_selenium2(self, by, timeout):
        end_time = time.time() + timeout
        while time.time() < end_time:
            try:
                # Tìm phần tử và click nếu có
                element = WebDriverWait(self.driver, 3).until(
                    EC.presence_of_element_located(by)
                )
                element.click()
                return True
            except TimeoutException:
                pass
            
            # Cuộn trang xuống và đợi phần tử xuất hiện
            ActionChains(self.driver).send_keys(Keys.PAGE_DOWN).perform()
            time.sleep(1)  # Thêm thời gian chờ sau khi cuộn trang
        return False
    def wait_try_click_scroll_selenium3(self, by, timeout):
        for _ in range(timeout):
            try:
                # Tìm phần tử và click nếu có
                WebDriverWait(self.driver, 3).until(EC.presence_of_element_located(by)).click()
                return True
            except:
                pass
            
            # Cuộn trang xuống 50px và giữ trang
            self.driver.execute_script("window.scrollBy(0, 50);")
            time.sleep(2)  # Chờ 2 giây để trang tải thêm phần tử

        return False
    def wait_try_delete_and_send_key(self, by_located, timeout, text):
        try:
            # Chờ phần tử xuất hiện trong thời gian timeout
            element = WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(by_located))
            # Gửi Ctrl + A, xóa nội dung
            element.send_keys(Keys.CONTROL + "a")
            element.send_keys(Keys.BACKSPACE)
            # Gửi text mới vào phần tử
            element.send_keys(text)
            return True
        except:
            return False
    def do_clear_text(self, by_located, timeout):
        try:
            element = WebDriverWait(self.driver, timeout).until(EC.presence_of_element_located(by_located))
            element.send_keys(Keys.CONTROL + "a", Keys.BACKSPACE)
            return True
        except:
            return False