# Báo cáo tiến độ – Tuần 3

- **Sinh viên** Phạm Duy Khang – MSSV 110124090 – Lớp DA24TTC
- **Đề tài** Tìm hiểu thuật toán K-Nearest Neighbors (KNN) và ứng dụng
- **GVHD** ThS. Ngô Thanh Huy
- **Thời gian** 09/11/2026 – 22/11/2026

## 1. Công việc đã thực hiện

- Cài đặt [mô hình KNN](../src/model.py) bằng Python và xây dựng [notebook minh họa](../src/demo_knn_iris.ipynb).
- Dùng `StratifiedKFold` chia 120 mẫu huấn luyện thành 5 phần. Mỗi lượt sử dụng 96 mẫu để huấn luyện và 24 mẫu để xác thực.
- Thử tám giá trị K, tính độ chính xác trung bình và độ lệch chuẩn giữa các lượt.
- So sánh các nhóm đặc trưng ở cùng một giá trị K. Khảo sát thêm độ đo khoảng cách và cách bỏ phiếu.
- Cài đặt phép tính khoảng cách và bỏ phiếu bằng NumPy để đối chiếu với scikit-learn.

## 2. Kết quả đạt được

- Trong [bảng lựa chọn K](../src/results/lua_chon_k.csv), K = 3 đạt độ chính xác trung bình cao nhất, 96,67%. Với K = 1, kết quả là 94,17%.
- Khi dùng riêng hai số đo đài hoa, độ chính xác trung bình đạt 75,83%. Dùng hai số đo cánh hoa đạt 95,00%. Dùng đủ bốn số đo đạt 96,67%. Xem [biểu đồ đối chiếu](../src/figures/nhom_dac_trung.png).
- Notebook cho phép thay bốn số đo của một mẫu mới và xem từng láng giềng đã bỏ phiếu cho loài nào.

## 3. Khó khăn, vướng mắc

- Nếu chuẩn hóa toàn bộ tập dữ liệu trước khi chia, các mẫu xác thực sẽ ảnh hưởng đến tham số chuẩn hóa. Pipeline tính lại trung bình và độ lệch chuẩn chỉ từ phần huấn luyện của từng lượt.
- Mỗi phần xác thực có 24 mẫu nên chỉ một lỗi cũng làm điểm của lượt đó thay đổi khoảng 4,17 điểm phần trăm.

## 4. Kế hoạch tuần tiếp theo (23/11 – 06/12/2026)

- Kiểm tra độ ổn định của cấu hình K = 3 và đối chiếu KNN với cây quyết định, SVM.
- Đánh giá mô hình trên 30 mẫu đã giữ riêng, lập ma trận nhầm lẫn và xem các láng giềng của từng mẫu sai.
- Hoàn thiện phần kết quả, kết luận và phụ lục mã nguồn.
