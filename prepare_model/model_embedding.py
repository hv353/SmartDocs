import os
import urllib.request

model_dir = "models"
model_file = "all-MiniLM-L6-v2-f16.gguf"
model_path = os.path.join(model_dir, model_file)
model_url = "https://gpt4all.io/models/gguf/all-MiniLM-L6-v2-f16.gguf"

os.makedirs(model_dir, exist_ok=True)

if not os.path.exists(model_path):
    print("Đang tải model, vui lòng chờ (~46MB)...")
    urllib.request.urlretrieve(model_url, model_path)
    print("Tải xong!")