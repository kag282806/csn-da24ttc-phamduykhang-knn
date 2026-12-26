# Báo cáo tiến độ – Tuần 1

- **Sinh viên** Phạm Duy Khang – MSSV 110124090 – Lớp DA24TTC
- **Đề tài** Tìm hiểu thuật toán K-Nearest Neighbors (KNN) và ứng dụng
- **GVHD** ThS. Ngô Thanh Huy
- **Thời gian** 12/10/2026 – 25/10/2026

## 1. Công việc đã thực hiện

- Xác định đầu vào của chương trình là bốn số đo của hoa Iris. Đầu ra là tên loài dự đoán.
- Tìm hiểu nguyên lý phân loại theo láng giềng gần nhất và cách bỏ phiếu giữa các mẫu đã có nhãn.
- Tập hợp tài liệu về KNN, bộ dữ liệu Iris và cách đánh giá mô hình phân loại trong scikit-learn.
- Xác định các bước thực nghiệm bằng Python, từ khảo sát dữ liệu đến giải thích từng dự đoán.

## 2. Kết quả đạt được

- Xây dựng [đề cương chi tiết](../thesis/doc/dcct-csn-da24ttc-110124090-phamduykhang-knn.docx) và [danh mục tài liệu tham khảo](../thesis/refs/README.md).
- Xác định hai câu hỏi chính. Giá trị K nào cho kết quả ổn định trên tập huấn luyện? Những láng giềng nào quyết định nhãn của một mẫu hoa?

## 3. Khó khăn, vướng mắc

- Một tỷ lệ dự đoán đúng chung chưa cho biết mô hình thường nhầm loài nào. Vì vậy, cần lưu cả nhãn thật, nhãn dự đoán và thông tin láng giềng của từng mẫu.

## 4. Kế hoạch tuần tiếp theo (26/10 – 08/11/2026)

- So sánh khoảng cách Euclid và Manhattan bằng ví dụ tính tay.
- Khảo sát số lượng mẫu theo loài và khoảng biến thiên của từng thuộc tính.
- Chọn cách chia dữ liệu để mỗi loài đều có mặt trong tập huấn luyện và tập kiểm tra.
