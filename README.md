# Tìm hiểu thuật toán K-Nearest Neighbors (KNN) và ứng dụng

Đồ án cơ sở ngành, Khoa Công nghệ Thông tin, Trường Đại học Trà Vinh.

\- Sinh viên: Phạm Duy Khang\
\- MSSV: 110124090\
\- Lớp: DA24TTC\
\- GitHub: [kag282806](https://github.com/kag282806)\
\- Giảng viên hướng dẫn: ThS. Ngô Thanh Huy\
\- Thời gian: 12/10/2026 đến 06/12/2026

## Giới thiệu

Đồ án tìm hiểu thuật toán K-Nearest Neighbors (KNN), một thuật toán học máy có giám sát được sử dụng trong các bài toán phân loại và hồi quy.

Nội dung nghiên cứu tập trung vào nguyên lý hoạt động của thuật toán, các phương pháp tính khoảng cách Euclidean, Manhattan, Minkowski, cách lựa chọn tham số K và ảnh hưởng của việc chuẩn hóa dữ liệu đến kết quả dự đoán.

Phần thực nghiệm sử dụng Python và thư viện scikit-learn để xây dựng mô hình phân loại hoa Iris, đánh giá độ chính xác và trực quan hóa kết quả.

## Công cụ

\- Ngôn ngữ lập trình: Python 3.12\
\- Môi trường phát triển: Visual Studio Code, Jupyter Notebook, Google Colab\
\- Thư viện xử lý dữ liệu: NumPy, Pandas\
\- Thư viện học máy: Scikit-learn\
\- Thư viện trực quan hóa: Matplotlib, Seaborn\
\- Giao diện ứng dụng: Streamlit\
\- Quản lý mã nguồn: Git, GitHub

## Các thư mục

\- `src`: Mã nguồn Python và notebook thực nghiệm.\
\- `src/figures`: Hình ảnh và biểu đồ thực nghiệm.\
\- `src/results`: Kết quả thực nghiệm dưới dạng CSV.\
\- `progress-report`: Báo cáo tiến độ thực hiện đồ án.\
\- `thesis/doc`: Quyển báo cáo Word và đề cương chi tiết.\
\- `thesis/pdf`: Quyển báo cáo PDF.\
\- `thesis/abs`: Tóm tắt nội dung đồ án.\
\- `thesis/html`: Bản tóm tắt HTML.\
\- `thesis/refs`: Tài liệu tham khảo.\
\- `slides`: Slide thuyết trình đồ án.\
\- `setup`: Hướng dẫn cài đặt và sử dụng.\
\- `requirements.txt`: Danh sách thư viện cần thiết.

## Cách chạy

Cách đơn giản nhất là mở file notebook trong thư mục `src` bằng Google Colab rồi chọn Runtime > Run all hoặc nhấn Ctrl + F9 để chạy toàn bộ chương trình.

Nếu chạy trên máy cá nhân thì cài đặt thư viện và mở Jupyter Notebook.

```bash
git clone https://github.com/kag282806/csn-da24ttc-phamduykhang-knn.git
cd csn-da24ttc-phamduykhang-knn
pip install -r requirements-notebook.txt
jupyter notebook
```

Notebook demo (chạy trên Google Colab): [Mở demo](https://colab.research.google.com/github/kag282806/csn-da24ttc-phamduykhang-knn/blob/main/src/demo_knn_iris.ipynb)

Notebook thực nghiệm: [Mở thực nghiệm](https://colab.research.google.com/github/kag282806/csn-da24ttc-phamduykhang-knn/blob/main/src/knn_experiments.ipynb)

### Chạy giao diện IRIS LAB

```bash
pip install -r requirements-streamlit.txt
python -m streamlit run src/app.py
```

## Dữ liệu

Đồ án sử dụng bộ dữ liệu Iris có sẵn trong thư viện scikit-learn, có nguồn gốc từ UCI Machine Learning Repository.

\- Tổng số mẫu: 150\
\- Số thuộc tính: 4\
\- Số lớp: 3\
\- Tập huấn luyện: 120 mẫu (80%)\
\- Tập kiểm tra: 30 mẫu (20%)

Bốn thuộc tính được sử dụng để phân loại:

| STT | Thuộc tính | Ý nghĩa | Đơn vị |
|---|---|---|---|
| 1 | Sepal Length | Chiều dài đài hoa | cm |
| 2 | Sepal Width | Chiều rộng đài hoa | cm |
| 3 | Petal Length | Chiều dài cánh hoa | cm |
| 4 | Petal Width | Chiều rộng cánh hoa | cm |

Ba loài hoa cần phân loại:

\- Iris Setosa\
\- Iris Versicolor\
\- Iris Virginica

## Kết quả

Thực nghiệm sử dụng phương pháp kiểm định chéo 5 phần (5-Fold Cross Validation) để lựa chọn giá trị K phù hợp.

| Giá trị K | Độ chính xác trung bình |
|---|---:|
| 1 | 94,17% |
| **3** | **96,67%** |
| 5 | 95,83% |
| 7 | 93,33% |
| 9 | 95,83% |
| 11 | 95,00% |
| 13 | 95,00% |
| 15 | 92,50% |

Kết quả đánh giá trên tập kiểm tra độc lập:

| Tiêu chí | Kết quả |
|---|---:|
| Giá trị K được chọn | 3 |
| Accuracy | 93,33% |
| Precision (Macro) | 94,44% |
| Recall (Macro) | 93,33% |
| F1-score (Macro) | 93,27% |
| Số mẫu dự đoán đúng | 28/30 |
| Số mẫu dự đoán sai | 2/30 |

Mô hình phân loại chính xác toàn bộ các mẫu Iris Setosa và Iris Versicolor trong tập kiểm tra. Hai mẫu Iris Virginica bị phân loại nhầm thành Iris Versicolor.

Kết quả thực nghiệm cho thấy thuật toán KNN hoạt động hiệu quả trên bộ dữ liệu Iris với cấu hình đã lựa chọn.

## Tiến độ

| Tuần | Thời gian | Công việc | Trạng thái |
|---|---|---|---|
| [1-2](progress-report/tuan-01.md) | 12/10 - 25/10 | Tìm hiểu đề tài, thu thập tài liệu và chuẩn bị môi trường | Hoàn thành |
| [3-4](progress-report/tuan-02.md) | 26/10 - 08/11 | Nghiên cứu thuật toán KNN, độ đo khoảng cách và lựa chọn K | Hoàn thành |
| [5-6](progress-report/tuan-03.md) | 09/11 - 22/11 | Xây dựng mô hình, lập trình Python và thực nghiệm | Hoàn thành |
| [7-8](progress-report/tuan-04.md) | 23/11 - 06/12 | Đánh giá kết quả, so sánh và hoàn thiện báo cáo | Hoàn thành |

## Tài liệu báo cáo

\- [Báo cáo đồ án (Word)](thesis/doc/110124090_PhamDuyKhang_BaoCao_KNN.docx)\
\- [Báo cáo đồ án (PDF)](thesis/pdf/110124090_PhamDuyKhang_BaoCao_KNN.pdf)\
\- [Đề cương chi tiết](thesis/doc/dcct-csn-da24ttc-110124090-phamduykhang-knn.docx)\
\- [Slide thuyết trình](slides/110124090_PhamDuyKhang_Slide_KNN.pptx)\
\- [Tài liệu tham khảo](thesis/refs/README.md)