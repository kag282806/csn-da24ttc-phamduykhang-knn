# Báo cáo tiến độ – Tuần 4

- **Sinh viên** Phạm Duy Khang – MSSV 110124090 – Lớp DA24TTC
- **Đề tài** Tìm hiểu thuật toán K-Nearest Neighbors (KNN) và ứng dụng
- **GVHD** ThS. Ngô Thanh Huy
- **Thời gian** 23/11/2026 – 06/12/2026

## 1. Công việc đã thực hiện

- Đối chiếu KNN, SVM, cây quyết định và mô hình luôn dự đoán lớp phổ biến nhất trên cùng năm phần kiểm định.
- Lặp lại kiểm định chéo 5 phần năm lần để khảo sát độ ổn định khi thay đổi cách chia.
- Huấn luyện KNN với K = 3 trên 120 mẫu. Đánh giá trên 30 mẫu kiểm tra bằng accuracy, precision, recall, F1 và ma trận nhầm lẫn.
- Phân tích các mẫu sai bằng khoảng cách và nhãn của ba láng giềng gần nhất. Hoàn thiện Chương 4, Chương 5 và phụ lục.

## 2. Kết quả đạt được

- Qua 5 phần kiểm định, KNN và SVM cùng đạt 96,67%. Cây quyết định đạt 95,83%. Xem [bảng so sánh mô hình](../src/results/so_sanh_mo_hinh.csv).
- Qua [25 lượt xác thực](../src/results/kiem_dinh_lap.csv), độ chính xác trung bình của KNN đạt 95,67%.
- Trên tập kiểm tra, mô hình dự đoán đúng 28/30 mẫu, tương ứng 93,33%. F1 trung bình macro đạt 93,27%.
- Hai mẫu 134 và 138 đều thuộc virginica. Trong cả hai trường hợp, hai trong ba láng giềng bỏ phiếu cho versicolor. [Biểu đồ láng giềng](../src/figures/lang_gieng_mau_sai.png) cho thấy thứ tự và khoảng cách của từng mẫu.
- Báo cáo có [bản Word](../thesis/doc/110124090_PhamDuyKhang_BaoCao_KNN.docx) và [bản PDF](../thesis/pdf/110124090_PhamDuyKhang_BaoCao_KNN.pdf).

## 3. Khó khăn, vướng mắc

- Chênh lệch 0,83 điểm phần trăm giữa KNN và cây quyết định tương ứng một mẫu trên 120 lượt dự đoán xác thực. Kết quả này chưa đủ để kết luận mô hình nào luôn tốt hơn.

## 4. Việc tiếp theo

- Rà soát báo cáo theo góp ý của giảng viên hướng dẫn và kiểm tra bản đề cương được duyệt.
- Chuẩn bị [slide thuyết trình](../slides/110124090_PhamDuyKhang_Slide_KNN.pptx) và trình diễn cách KNN bỏ phiếu cho một mẫu hoa trên Google Colab.
