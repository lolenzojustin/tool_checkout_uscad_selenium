# tạo profile trên app gologin => copy thư mực profile về máy -> Xóa profile trên app đi
# Trong lập trình, API (Application Programming Interface) là một tập hợp các quy tắc và giao thức cho phép các ứng dụng giao tiếp với nhau. API cung cấp các phương thức, hàm và công cụ để phần mềm có thể tương tác với các phần mềm khác, ví dụ như truy xuất dữ liệu từ một dịch vụ hoặc tương tác với cơ sở dữ liệu.

# Call API (gọi API) là hành động mà trong đó một ứng dụng hoặc hệ thống gửi yêu cầu (request) đến một API để truy cập dữ liệu hoặc thực hiện một hành động nào đó, sau đó API sẽ trả về một kết quả (response). Ví dụ, một ứng dụng có thể gọi API của một dịch vụ thời tiết để lấy thông tin dự báo thời tiết.

# Nói cách khác, gọi API là việc yêu cầu dữ liệu hoặc dịch vụ từ một hệ thống khác thông qua API mà hệ thống đó cung cấp.
import requests
import time
import shutil
import os
import subprocess
BASE_URL = "https://api.gologin.com/"
class Gologin:
    def __init__(self, api_key,path_folder_profile,position) -> None:
        self.api_key = api_key
        self.path_folder_profile = path_folder_profile
        self.position = position
    def create_profile(self):
        
        headers = {
            'Authorization': f"Bearer {self.api_key}",
            'Content-Type' : 'application/json'
        }
        new_fingerprint = self.get_new_fingerprint()
        while True:
            try:
                response_create_profile = requests.post(url=BASE_URL + "/browser",headers=headers, json=new_fingerprint,timeout=100).json()
                
                id_profile = response_create_profile['id']
                return id_profile
            except:
                time.sleep(1)
    def open_profile(self, id_profile):
        data = {"profileId": id_profile,
                "sync": True}

        headers = {
            'Content-Type': 'application/json'
        }

        response = requests.post(url= "http://localhost:36912/browser/start-profile", json= data, headers=headers).json()

        print("response khi mở: ", response)

        port = response['wsUrl'].split("127.0.0.1:")[-1].split("/")[0]

        time.sleep(1)

        path_profile_old = os.path.join(r"C:\Users\HLC\Desktop\Python\tucodePython\Buoi5\profile",id_profile)
        path_profile_new = os.path.join(self.path_folder_profile, id_profile)
        try:
            shutil.copytree(path_profile_old, 
                            path_profile_new,
                            dirs_exist_ok=True)
        except:
            pass
        return port
    def stop_profile(self,id_profile):
        data = {"profileId": id_profile}
        headers = {
            'Content-Type' : 'application/json'
        }
        requests.post(url="http://localhost:36912/browser/stop-profile", json=data,headers= headers)
        # time.sleep(1)
    def re_open_profile(self,path_profile):
        port = 8000 + int(self.position)
        parameter = [
                    r"C:\Users\HLC\.gologin\browser\orbita-browser-134\chrome.exe",
                     f"--user-data-dir={path_profile}",
                     "--donut-pie=undefined",
                     "--webrtc-ip-handling-policy=default_public_interface_only",
                     "--component-updater=fast-update,initial-delay=0.1",
                     "--disable-features=PrintCompositorLPAC",
                     "--font-masking-mode=2",
                     "--restore-last-session",
                     "--lang=vi-VN",
                     "--disable-encryption",
                     "--flag-switches-begin",
                     "--flag-switches-end",
                     f"--remote-debugging-port={port}"
                     ]
        subprocess.Popen(parameter)
        return port
    def delete_profile(self,id_profile):
        headers = {
            'Authorization': f"Bearer {self.api_key}",
            'Content-Type' : 'application/json'
        }
        requests.delete(url=BASE_URL + f"/browser/{id_profile}" ,headers=headers)
# api_key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI2Njg3NjM4ZTEyNWE1MDljN2U1NzM3YWYiLCJ0eXBlIjoiZGV2Iiwiand0aWQiOiI2NmJhMWUzYThmNTgzZGYzMTFjYmQ1ZDMifQ.oE7SHa0iItTolKBRnMGcQkN5OEO9OLR5MNQ-7DYG4xE"
    def get_new_fingerprint(self):
        headers = {
            'Authorization': f"Bearer {self.api_key}",
            'Content-Type' : 'application/json'
        }
        # lấy vân tay mới
        fingerprint = requests.get(url=BASE_URL + "/browser/fingerprint?os=win",headers=headers,timeout=100).json()
        navigator_new = fingerprint['navigator']
        navigator_new['userAgent'] = navigator_new['userAgent'].replace("137", "134")

        # tạo profile mới
                
        data = {
                        "name": "test",
                        "browserType": "chrome",
                        "os": "win",
                        "startUrl": "https://www.google.com/",
                        "debugMode": True,
                        "navigator": navigator_new,
                        "proxy": {
                            "mode": "none",
                            "host": "string",
                            "port": 0,
                            "username": "string",
                            "password": "string"
                        },
                        "timezone": {
                            "enabled": True,
                            "fillBasedOnIp": True,
                            "timezone": ""
                        },
                        "audioContext": {
                            "mode": "noise"
                        },
                        "canvas": {
                            "mode": "noise"
                        },
                        "fonts": {
                            "families": [
                                "string"
                            ],
                            "enableMasking": True,
                            "enableDomRect": True
                        },
                        "mediaDevices": fingerprint['mediaDevices'],
                        "webRTC": {
                            "mode": "alerted",
                            "enabled": True,
                            "customize": True,
                            "localIpMasking": False,
                            "fillBasedOnIp": True
                        },
                        "webGL": {
                            "mode": "noise"
                        },
                        "clientRects": {
                            "mode": "noise"
                        },
                        "webGLMetadata": {
                            "mode": "mask",
                            "vendor": fingerprint['webGLMetadata']['vendor'],
                            "renderer": fingerprint['webGLMetadata']['renderer']
                        },
                        "webglParams": fingerprint['webglParams'],
                    }
        return data
if __name__ == "__main__":
    g = Gologin(api_key="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiI2Njg3NjM4ZTEyNWE1MDljN2U1NzM3YWYiLCJ0eXBlIjoiZGV2Iiwiand0aWQiOiI2NmJhMWUzYThmNTgzZGYzMTFjYmQ1ZDMifQ.oE7SHa0iItTolKBRnMGcQkN5OEO9OLR5MNQ-7DYG4xE",
                path_folder_profile=r"C:\Users\HLC\Desktop\Python\tucodePython\Buoi4\Controller\profile",
                position = 1)
    # Bước 1: Tạo
    id = g.create_profile()
    print("đã tạo profile")
    time.sleep(1)
    # Bước 2: Mở để gologin tự tạo thư mục profile
    g.open_profile(id_profile=id)
    time.sleep(1)
    # Bước 3: Copy thư mục vừa tạo về máy tính

    # Bước 4: Đóng trình duyệt
    g.stop_profile(id_profile=id)
    print("đã đóng")
    # Bước 5: Xóa profile trên sever gologin
    g.delete_profile(id_profile=id)
    print("đã xóa")
    # Bước 6: Mở lại trình duyệt từ đường dẫn profile vừa copy ở port xxx ( subprocess)
    path_profile_id = os.path.join(g.path_folder_profile,id)
    port = g.re_open_profile(path_profile=path_profile_id)
    
    print("đã mở lại, hay kết nối selenium với port này:",port)
    # Bước 7: Kết nối selenium với trình duyệt ở địa chỉ xxx

