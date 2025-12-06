# from Controller.BrowserController import*
# class FB(Browser):
#     def __init__(self,port):
#         super().__init__(port)
#     def login(self):
#         self.driver.get("https://www.facebook.com/")
#         self.do_sendkeys(by_located=(By.ID, "email"),timeout=100,text="123432423")
#         self.do_sendkeys(by_located=(By.XPATH, "//input[@type = 'password']"),timeout=100,text="thang@123")
#         self.do_click(by_located=(By.XPATH, "//button[@type = 'submit']"), timeout=100)
#         if self.check_text(text="Đăng nhập Facebook.", timeout=5):
#             print("login lỗi rồi bạn ơi")
#         self.driver.quit