# Thuật toán K-Nearest Neighbors (KNN) và ứng dụng thực tế

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kag282806/csn-da24ttc-phamduykhang-knn/blob/main/src/demo_knn_iris.ipynb)

[Xem báo cáo PDF](thesis/pdf/110124090_PhamDuyKhang_BaoCao_KNN.pdf) · [Báo cáo Word](thesis/doc/110124090_PhamDuyKhang_BaoCao_KNN.docx) · [Đề cương chi tiết](thesis/doc/dcct-csn-da24ttc-110124090-phamduykhang-knn.docx) · [Slide báo cáo](slides/110124090_PhamDuyKhang_Slide_KNN.pptx)

Đồ án cơ sở ngành – Khoa Công nghệ thông tin, Trường Đại học Trà Vinh.

| Thông tin | Nội dung |
|---|---|
| Sinh viên | Phạm Duy Khang |
| MSSV | 110124090 |
| Lớp | DA24TTC |
| Giảng viên hướng dẫn | ThS. Ngô Thanh Huy |
| Năm thực hiện | 2026 |

## Giới thiệu

Đồ án tìm hiểu thuật toán K-Nearest Neighbors (KNN), các độ đo khoảng cách, ảnh hưởng của tham số K và bước chuẩn hóa dữ liệu. Phần thực nghiệm xây dựng mô hình phân loại ba loài hoa Iris bằng Python và thư viện scikit-learn, kết hợp kiểm định chéo và đánh giá trên tập kiểm tra độc lập.

## Cấu trúc repository

| Đường dẫn | Nội dung |
|---|---|
| [src/demo_knn_iris.ipynb](src/demo_knn_iris.ipynb) | Notebook minh họa dữ liệu, thuật toán, kết quả, dự đoán và biểu đồ |
| [src/model.py](src/model.py) | Mô hình KNN và chương trình chạy bằng Terminal |
| [src/app.py](src/app.py) | Giao diện IRIS LAB bằng Streamlit (tùy chọn) |
| [setup](setup/) | Hướng dẫn cài đặt và sử dụng |
| [progress-report](progress-report/) | Tổng hợp tiến độ hiện có |
| [thesis/abs](thesis/abs/) | Tóm tắt đồ án và kết quả phân loại |
| [thesis/doc](thesis/doc/) | Báo cáo và đề cương chi tiết, mỗi tài liệu là một tệp Word |
| [thesis/html](thesis/html/) | Bản tóm tắt HTML để đọc sau khi tải dự án |
| [thesis/pdf](thesis/pdf/) | Báo cáo PDF xuất từ bản Word |
| [thesis/refs](thesis/refs/) | Danh mục tài liệu tham khảo |
| [slides](slides/) | Slide PowerPoint báo cáo đồ án (10 slide) |
| requirements.txt | Thư viện cho mô hình và thực nghiệm |

## Công cụ

Python 3.12, NumPy, pandas, Matplotlib, scikit-learn 1.8.0. Có thể sử dụng Visual Studio Code hoặc Jupyter Notebook. Streamlit chỉ cần khi muốn chạy lại giao diện IRIS LAB.

## Cách chạy

### 1. Chạy trên Google Colab (khuyến nghị khi xem demo)

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kag282806/csn-da24ttc-phamduykhang-knn/blob/main/src/demo_knn_iris.ipynb)

Mở notebook bằng nút trên, chọn **Runtime > Run all** (hoặc Ctrl+F9) để chạy toàn bộ chương trình. Không cần cài Python trên máy, nhập lại mã nguồn hay tải dữ liệu Iris. Notebook sử dụng các thư viện Python phổ biến có sẵn trên Colab. Có thể xem biểu đồ và kết quả ngay bên dưới từng ô. 

Link trực tiếp: [Mở notebook demo KNN trên Google Colab](https://colab.research.google.com/github/kag282806/csn-da24ttc-phamduykhang-knn/blob/main/src/demo_knn_iris.ipynb).

### 2. Chạy trực tiếp bằng Python (không cần web)

Tại thư mục gốc dự án:

```powershell
python -m pip install -r requirements.txt
python src/model.py
```

Ví dụ phân loại mẫu mới:

```powershell
python src/model.py --sample 5.1 3.5 1.4 0.2
```

Bốn số đo lần lượt là chiều dài đài hoa, chiều rộng đài hoa, chiều dài cánh hoa, chiều rộng cánh hoa (cm).

### 3. Chạy notebook

Mở [src/demo_knn_iris.ipynb](src/demo_knn_iris.ipynb) trong VS Code với Jupyter extension hoặc Jupyter Notebook.

```powershell
python -m pip install -r requirements-notebook.txt
python -m notebook
```

Chọn notebook, rồi chạy tất cả các ô lệnh. Có thể tải file notebook lên Colab nếu muốn làm việc trực tuyến.

### 4. Chạy giao diện IRIS LAB (tùy chọn)

```powershell
python -m pip install -r requirements-streamlit.txt
python -m streamlit run src/app.py
```

## Dữ liệu và kết quả

Dùng tập Iris tích hợp trong scikit-learn gồm 150 mẫu, 4 đặc trưng và 3 lớp cân bằng. Chương trình chia dữ liệu theo tỷ lệ 80/20, giữ nguyên tỷ lệ các lớp và đặt `random_state = 42`. Trên tập huấn luyện, chương trình dùng kiểm định chéo 5 phần để so sánh các giá trị K lẻ từ 1 đến 15.

| Chỉ tiêu | Kết quả |
|---|---:|
| Số mẫu huấn luyện | 120 |
| Số mẫu kiểm tra | 30 |
| K được chọn | 3 |
| Accuracy kiểm định chéo | 96,67% |
| Số dự đoán đúng | 28/30 |
| Accuracy tập kiểm tra | 93,33% |

Kết quả đã được tái lập trong chương trình Python và notebook. Đây là kết quả trên cấu hình dữ liệu cụ thể, không khẳng định thuật toán luôn đạt độ chính xác này trên dữ liệu khác.
