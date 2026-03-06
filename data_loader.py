import pandas as pd
from sklearn.model_selection import train_test_split

def load_dataset():
    print("Loading dataset...")

    # CSV 文件路径
    csv_path = "data/breast_cancer.csv"

    # 指定列名（如果 CSV 没有列头）
    columns = ["id", "diagnosis"] + [f"feature_{i}" for i in range(1, 31)]

    df = pd.read_csv(csv_path, names=columns)

    # 删除 ID
    df = df.drop(columns=["id"])

    # 标签
    y = df["diagnosis"].map({"M": 1, "B": 0})

    # 特征
    X = df.drop(columns=["diagnosis"])

    # 切分训练/测试集
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    print("Dataset loaded")
    print("Train size:", len(X_train))
    print("Test size:", len(X_test))

    return X_train, X_test, y_train, y_test