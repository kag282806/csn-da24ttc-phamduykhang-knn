"""Mô hình KNN phân loại Iris — Phạm Duy Khang, 110124090."""

import argparse

import numpy as np
from sklearn.datasets import load_iris
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

iris = load_iris()
X, y = iris.data, iris.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
K_VALUES = (1, 3, 5, 7, 9, 11, 13, 15)


def build_model(k=3, metric="euclidean"):
    """Tạo pipeline chưa huấn luyện để dùng trong kiểm định chéo."""
    if not 1 <= k <= len(X_train):
        raise ValueError("K phải nằm trong khoảng 1 đến số mẫu huấn luyện.")
    return make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=k, metric=metric, weights="uniform"),
    )


def train_model(k=3, metric="euclidean"):
    """Huấn luyện trên 120 mẫu; giữ độc lập tập kiểm tra."""
    return build_model(k, metric).fit(X_train, y_train)


def cross_validate():
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    return {
        k: cross_val_score(build_model(k), X_train, y_train, cv=cv)
        for k in K_VALUES
    }


def main():
    parser = argparse.ArgumentParser(description="IRIS LAB – phân loại hoa Iris bằng KNN")
    parser.add_argument("--sample", nargs=4, type=float, metavar=("SL", "SW", "PL", "PW"),
                        help="Bốn số đo đài/cánh hoa (cm), theo thứ tự dài, rộng.")
    args = parser.parse_args()
    results = cross_validate()
    best_k = max(K_VALUES, key=lambda k: results[k].mean())
    print("K   CV accuracy (mean)    CV std")
    for k, scores in results.items():
        print(f"{k:2d}  {scores.mean():.2%}                {scores.std():.2%}")
    model = train_model(best_k)
    pred = model.predict(X_test)
    print(f"\nK = {best_k}; Accuracy = {accuracy_score(y_test, pred):.2%}")
    print(f"Đúng {np.sum(pred == y_test)}/{len(y_test)} mẫu")
    print("Ma trận nhầm lẫn:\n", confusion_matrix(y_test, pred))
    print(classification_report(y_test, pred, target_names=iris.target_names, zero_division=0))
    if args.sample:
        sample = np.asarray(args.sample, dtype=float).reshape(1, -1)
        if not np.isfinite(sample).all() or (sample <= 0).any():
            parser.error("Các số đo phải hữu hạn và lớn hơn 0.")
        if (sample < X_train.min(axis=0)).any() or (sample > X_train.max(axis=0)).any():
            print("Lưu ý: mẫu nằm ngoài phạm vi dữ liệu huấn luyện.")
        print("Dự đoán: Iris " + iris.target_names[model.predict(sample)[0]])
        print("Tỷ lệ phiếu:", model.predict_proba(sample)[0])


if __name__ == "__main__":
    main()
