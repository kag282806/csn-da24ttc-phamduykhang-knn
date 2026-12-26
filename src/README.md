# Mã nguồn và thực nghiệm KNN

Chọn một trong hai notebook rồi nhấn **Runtime → Run all** trên Google Colab.

| Nội dung | Chạy trực tuyến | Xem mã nguồn |
|---|---|---|
| Dự đoán loài hoa, thay bốn số đo và xem ba láng giềng gần nhất | [Mở demo](https://colab.research.google.com/github/kag282806/csn-da24ttc-phamduykhang-knn/blob/main/src/demo_knn_iris.ipynb) | [demo_knn_iris.ipynb](demo_knn_iris.ipynb) |
| Chọn K, so sánh mô hình, phân tích mẫu sai và xuất PNG, CSV | [Mở thực nghiệm](https://colab.research.google.com/github/kag282806/csn-da24ttc-phamduykhang-knn/blob/main/src/knn_experiments.ipynb) | [knn_experiments.ipynb](knn_experiments.ipynb) |

## Kết quả chính

Trên 120 mẫu huấn luyện, K = 3 đạt độ chính xác trung bình cao nhất qua 5 phần kiểm định (96,67%). Trên 30 mẫu kiểm tra độc lập, mô hình phân loại đúng 28 mẫu (93,33%). Hai mẫu sai đều thuộc virginica.

![Ma trận nhầm lẫn trên tập kiểm tra](figures/ma_tran_nham_lan.png)

## Đối chiếu với Chương 4

| Mục báo cáo | Biểu đồ | Số liệu |
|---|---|---|
| 4.1 | [Lựa chọn K](figures/lua_chon_k.png) | [Điểm từng phần](results/lua_chon_k.csv) |
| 4.2 | [Precision, recall và F1](figures/chi_so_theo_lop.png) | [Chỉ số theo loài](results/danh_gia_theo_lop.csv) |
| 4.3 – 4.4 | [Ba láng giềng của hai mẫu sai](figures/lang_gieng_mau_sai.png) | [Dự đoán trên 30 mẫu](results/du_doan_kiem_tra.csv) |
| 4.5 | [Khoảng cách và bỏ phiếu](figures/cau_hinh_knn.png) | [Tám cấu hình](results/cau_hinh_knn.csv) |
| 4.6 | [Nhóm đặc trưng](figures/nhom_dac_trung.png) | [Điểm của năm nhóm](results/nhom_dac_trung.csv) |
| 4.7 | [So sánh mô hình](figures/so_sanh_mo_hinh.png) | [Bốn mô hình](results/so_sanh_mo_hinh.csv) |
| 4.8 | [Kiểm định chéo lặp](figures/kiem_dinh_lap.png) | [Điểm của 25 lượt](results/kiem_dinh_lap.csv) |

Trong các bảng CSV, cột có đuôi `_pct` dùng thang 0–100. Các cột precision, recall và F1 dùng thang 0–1. Chỉ số `id_iris` là số thứ tự dòng trong bộ dữ liệu gốc, bắt đầu từ 0.

## Chạy bằng Python

- [model.py](model.py) huấn luyện, đánh giá và dự đoán từ bốn số đo truyền qua dòng lệnh.
- [app.py](app.py) chạy giao diện IRIS LAB bằng Streamlit.
- [Hướng dẫn cài đặt](../setup/README.md) trình bày cách chạy trên máy cá nhân.

Xem [toàn bộ biểu đồ](figures/), [các bảng kết quả](results/) và [báo cáo PDF](../thesis/pdf/110124090_PhamDuyKhang_BaoCao_KNN.pdf).
