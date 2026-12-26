# Thuật toán K-Nearest Neighbors (KNN) và ứng dụng thực tế

Đồ án dùng bốn số đo của đài hoa và cánh hoa để phân loại ba loài Iris gồm setosa, versicolor và virginica. Với một mẫu mới, thuật toán KNN tìm K mẫu gần nhất trong tập huấn luyện rồi chọn loài nhận nhiều phiếu nhất.

Bộ dữ liệu Iris có 150 mẫu, mỗi loài có 50 mẫu. Chương trình dành 120 mẫu cho huấn luyện và giữ riêng 30 mẫu để kiểm tra. Trong mỗi lượt kiểm định chéo, chương trình chỉ dùng phần dữ liệu huấn luyện để tính trung bình và độ lệch chuẩn cho bước chuẩn hóa.

Trong các giá trị K lẻ từ 1 đến 15, K = 3 đạt độ chính xác trung bình cao nhất qua 5 phần kiểm định, ở mức 96,67%. Trên tập kiểm tra, mô hình dự đoán đúng 28 trong 30 mẫu, tương ứng 93,33%. Hai mẫu sai đều là virginica và cùng được dự đoán thành versicolor.

Kết quả này gắn với cách chia dữ liệu đã chọn. Vì tập kiểm tra chỉ có 30 mẫu, mỗi dự đoán sai làm độ chính xác thay đổi khoảng 3,33 điểm phần trăm.

[Xem báo cáo đầy đủ](../pdf/110124090_PhamDuyKhang_BaoCao_KNN.pdf) · [Mở notebook](../../src/demo_knn_iris.ipynb)
