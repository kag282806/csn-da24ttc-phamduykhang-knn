# Chạy trực tuyến trên Google Colab

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kag282806/csn-da24ttc-phamduykhang-knn/blob/main/src/demo_knn_iris.ipynb)

Nhấn nút, chọn Runtime > Run all. Không cần tải báo cáo, dữ liệu hay chép code thủ công.

# Hướng dẫn cài đặt (Windows)

1. Cài Python 3.12 và Visual Studio Code, chọn tùy chọn thêm Python vào PATH khi cài đặt.
2. Mở thư mục gốc repository bằng File > Open Folder trong VS Code.
3. Mở Terminal > New Terminal (PowerShell).
4. Tạo môi trường ảo và cài thư viện:

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe src/model.py
```

Lệnh trên gọi trực tiếp Python trong môi trường ảo, không cần thay đổi PowerShell Execution Policy.

Chạy notebook: cài extension Jupyter trong VS Code, mở `src/demo_knn_iris.ipynb`, chọn kernel là Python của `.venv`, sau đó chọn Run All. Nếu thiếu thư viện kernel, chạy:

```powershell
.venv\Scripts\python.exe -m pip install ipykernel
```

Giao diện IRIS LAB tùy chọn:

```powershell
.venv\Scripts\python.exe -m pip install -r requirements-streamlit.txt
.venv\Scripts\python.exe -m streamlit run src/app.py
```

Không cần tải dữ liệu Iris từ Internet. Giao diện sử dụng ảnh minh họa trực tuyến, nhưng mô hình không phụ thuộc vào các ảnh này.
