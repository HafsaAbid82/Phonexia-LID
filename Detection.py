import http.client
import mimetypes
import os
import json
import time
file_path = "Sample_Sindhi.mp3"
boundary = "----WebKitFormBoundary7MA4YWxkTrZu0gW"
with open(file_path, "rb") as f:
    file_data = f.read()
payload = (
    f"--{boundary}\r\n"
    f"Content-Disposition: form-data; name=\"file\"; filename=\"{os.path.basename(file_path)}\"\r\n"
    f"Content-Type: {mimetypes.guess_type(file_path)[0] or 'application/octet-stream'}\r\n\r\n"
).encode("utf-8") + file_data + f"\r\n--{boundary}--\r\n".encode("utf-8")
conn = http.client.HTTPSConnection("aarvexw55il8.demo.cloud.phonexia.com")
headers = {
    "Content-Type": f"multipart/form-data; boundary={boundary}",
    "Accept": "application/json"
}
conn.request("POST", "/api/technology/language-identification", body=payload, headers=headers)
res = conn.getresponse()
print("Upload response status:", res.status)
data = res.read().decode("utf-8")
print("Upload response:", data)
json_data = json.loads(data)
task_id = json_data["task"]["task_id"]
print("Task ID:", task_id)
time.sleep(1)  
conn2 = http.client.HTTPSConnection("aarvexw55il8.demo.cloud.phonexia.com")
headers2 = {"Accept": "application/json"}
url = f"/api/technology/language-identification/{task_id}"
conn2.request("GET", url, headers=headers2)
res2 = conn2.getresponse()
data2 = res2.read().decode("utf-8")
print("Result status:", res2.status)
print("Result:", data2)

