# 🤖 QA Bot - Hệ thống hỏi đáp từ tài liệu PDF

Hệ thống cho phép bạn đặt câu hỏi bằng tiếng Việt dựa trên nội dung các file PDF, sử dụng mô hình ngôn ngữ VinALLaMA chạy hoàn toàn offline trên máy local.

---

## 📁 Cấu trúc thư mục

```
SmartDocs/
├── data/                          # Đặt các file PDF vào đây
├── models/                        # Chứa các model AI (tự động tạo)
│   ├── all-MiniLM-L6-v2-f16.gguf # Embedding model (~46MB)
│   └── vinallama-7b-chat_q5_0.gguf # LLM model (~5GB)
├── vectorstores/
│   └── db_faiss/                  # Vector database (tự động tạo)
├── Embedding/
│   └── prepare_vector_db.py       # Tạo vector DB từ PDF
├── prepare_model/
│   ├── model_embedding.py         # Tải embedding model
│   └── model_llm.py               # Tải LLM model
├── qabot.py                       # Chương trình hỏi đáp chính
└── setup.txt                      # Danh sách thư viện cần cài
```

---

## ⚙️ Yêu cầu hệ thống

- Python **3.9+**
- RAM tối thiểu **8GB** (khuyến nghị 16GB)
- Dung lượng ổ cứng trống **~6GB**
- Kết nối internet (chỉ cần khi tải model lần đầu)

---

## 🚀 Hướng dẫn cài đặt

### Bước 1: Cài đặt thư viện

```bash
pip install -r setup.txt
```

Hoặc cài trực tiếp:

```bash
pip install ctransformers transformers langchain langchain-community langchain-core torch pypdf sentence-transformers gpt4all faiss-cpu openai huggingface_hub
```

> Nếu có GPU NVIDIA, thay `ctransformers` bằng `ctransformers[cuda]` để tăng tốc độ xử lý.

---

### Bước 2: Tải Embedding Model (~46MB)

```bash
python prepare_model/model_embedding.py
```

Model sẽ được lưu vào `models/all-MiniLM-L6-v2-f16.gguf`.

---

### Bước 3: Tải LLM Model (~5GB)

```bash
python prepare_model/model_llm.py
```

Model sẽ được lưu vào `models/vinallama-7b-chat_q5_0.gguf`.

> ⏳ Quá trình tải có thể mất nhiều thời gian tùy tốc độ mạng.

---

### Bước 4: Thêm tài liệu PDF

Sao chép các file PDF bạn muốn hỏi đáp vào thư mục `data/`:

```
data/
├── tailieu1.pdf
├── tailieu2.pdf
└── ...
```

---

### Bước 5: Tạo Vector Database

```bash
python Embedding/prepare_vector_db.py
```

Lệnh này sẽ đọc toàn bộ PDF trong `data/`, chia nhỏ nội dung và lưu vào `vectorstores/db_faiss/`.

> Chỉ cần chạy lại bước này khi bạn thêm hoặc thay đổi file PDF.

---

## 💬 Sử dụng

```bash
python qabot.py
```

Sau khi khởi động, nhập câu hỏi trực tiếp vào terminal:

```
Nhập câu hỏi (gõ 'exit' để thoát): Ngày 18/12, SHB đã làm gì?

Trả lời: ...

Nhập câu hỏi (gõ 'exit' để thoát): exit
Thoát chương trình.
```

---

## 🔄 Tổng quan luồng hoạt động

```
[Lần đầu]
PDF files → Embedding/prepare_vector_db.py → FAISS Vector DB

[Mỗi lần hỏi]
Câu hỏi → Tìm chunks liên quan trong FAISS → VinALLaMA → Trả lời
```

---

## ❓ Xử lý lỗi thường gặp

**Lỗi `allow_dangerous_deserialization`:**
```python
# Trong qabot.py, sửa dòng load_local thành:
db = FAISS.load_local(vector_db_path, embedding_model, allow_dangerous_deserialization=True)
```

**Lỗi không tìm thấy file model:**
Kiểm tra thư mục `models/` đã có đủ 2 file `.gguf` chưa, nếu chưa chạy lại các file trong `prepare_model/`.

**Lỗi không tìm thấy Vector DB:**
Đảm bảo đã chạy `Embedding/prepare_vector_db.py` và thư mục `data/` có ít nhất 1 file PDF.