# Báo cáo tiến độ – Tuần 2

- **Sinh viên** Phạm Duy Khang – MSSV 110124090 – Lớp DA24TTC
- **Đề tài** Tìm hiểu thuật toán K-Nearest Neighbors (KNN) và ứng dụng
- **GVHD** ThS. Ngô Thanh Huy
- **Thời gian** 26/10/2026 – 08/11/2026

## 1. Công việc đã thực hiện

- Tìm hiểu khoảng cách Euclid, Manhattan và dạng tổng quát Minkowski. Đối chiếu cách bỏ phiếu đồng đều với cách ưu tiên láng giềng ở gần.
- Nạp dữ liệu bằng `load_iris()`, kiểm tra số mẫu và các giá trị khuyết.
- Vẽ biểu đồ chiều dài và chiều rộng cánh hoa để quan sát sự phân bố của ba loài.
- Chia dữ liệu theo tỷ lệ 80/20 với `stratify=y` và `random_state=42`.
- Trình bày nguyên lý KNN, cách chuẩn hóa và các chỉ số đánh giá trong hai chương đầu của báo cáo.

## 2. Kết quả đạt được

- Dữ liệu có 150 mẫu, 4 thuộc tính số và 3 lớp cân bằng. Không có giá trị khuyết.
- Mỗi loài có 40 mẫu huấn luyện và 10 mẫu kiểm tra. [Bảng phân chia dữ liệu](../src/results/tong_quan_du_lieu.csv) ghi lại số lượng theo lớp.
- Trên [biểu đồ cánh hoa](../src/figures/phan_bo_canh_hoa.png), các điểm setosa tạo thành một nhóm riêng. Một số điểm versicolor và virginica nằm gần nhau.

## 3. Khó khăn, vướng mắc

- Các thuộc tính đều tính bằng cm nhưng có khoảng biến thiên khác nhau. Thuộc tính biến thiên nhiều có thể ảnh hưởng mạnh đến khoảng cách. Cần so sánh kết quả khi có và khi không chuẩn hóa.

## 4. Kế hoạch tuần tiếp theo (09/11 – 22/11/2026)

- Đưa `StandardScaler` và `KNeighborsClassifier` vào cùng một pipeline.
- Thử K lẻ từ 1 đến 15 bằng kiểm định chéo 5 phần trên tập huấn luyện.
- Viết chương trình dự đoán mẫu mới và hiển thị các láng giềng gần nhất.
