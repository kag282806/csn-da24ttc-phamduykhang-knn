# Hướng dẫn cài đặt môi trường

## Yêu cầu

- Python 3.12 và pip khi chạy trên máy cá nhân.
- Trình duyệt và kết nối Internet khi dùng Google Colab.

## Cài đặt trên máy cá nhân

Mở Terminal trong thư mục gốc của dự án, nơi có `requirements-notebook.txt`.

1. Kiểm tra Python và tạo môi trường ảo.

   ```bash
   python --version
   python -m venv .venv
   ```

2. Cài thư viện và mở Jupyter Notebook. Chọn nhóm lệnh phù hợp với hệ điều hành.

   **Windows PowerShell**

   ```powershell
   .\.venv\Scripts\python.exe -m pip install -r requirements-notebook.txt
   .\.venv\Scripts\python.exe -m notebook
   ```

   **macOS hoặc Linux**

   ```bash
   .venv/bin/python -m pip install -r requirements-notebook.txt
   .venv/bin/python -m notebook
   ```

3. Trong Jupyter, mở `src/demo_knn_iris.ipynb` để dự đoán một mẫu hoa hoặc `src/knn_experiments.ipynb` để tạo lại toàn bộ biểu đồ và bảng số liệu. Chọn **Run All Cells**.

## Chạy trên Google Colab

Mở [bản demo](https://colab.research.google.com/github/kag282806/csn-da24ttc-phamduykhang-knn/blob/main/src/demo_knn_iris.ipynb) hoặc [bản thực nghiệm](https://colab.research.google.com/github/kag282806/csn-da24ttc-phamduykhang-knn/blob/main/src/knn_experiments.ipynb). Chọn **Runtime → Run all**. Cả hai notebook đều tự nạp dữ liệu.

Trong bản demo, đến mục 5 để thay các số đo rồi chạy lại ô này. Giá trị mặc định là 5,0 cm, 3,4 cm, 1,5 cm và 0,2 cm. Cả ba láng giềng đều bỏ phiếu cho *Iris setosa*.

Nếu liên kết GitHub chưa truy cập được, tải notebook về máy, chọn **File → Upload notebook** trong Colab rồi mở tệp vừa tải.

## Dữ liệu và kết quả

Dữ liệu Iris nằm trong scikit-learn. Chương trình chia 120 mẫu huấn luyện và 30 mẫu kiểm tra, giữ nguyên tỷ lệ các loài và dùng `random_state=42`. Kết quả tham chiếu được tạo bằng scikit-learn 1.8.0.

Notebook thực nghiệm lưu 10 ảnh PNG trong `figures/` và 8 bảng CSV trong `results/`. Trên Colab, tải các tệp cần giữ từ thanh **Files** trước khi kết thúc phiên. Chạy notebook trên Colab không tự cập nhật GitHub.

## Giao diện IRIS LAB trên Windows

Từ thư mục gốc dự án, dùng môi trường ảo đã tạo ở trên. Có thể mở Terminal thứ hai nếu Jupyter đang chạy.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-streamlit.txt
.\.venv\Scripts\python.exe -m streamlit run src/app.py
```
