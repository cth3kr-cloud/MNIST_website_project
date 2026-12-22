import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from tensorflow.keras.datasets import mnist
import os


def main():
    (x_train, y_train), (x_test, y_test) = mnist.load_data()

    print("MNIST 데이터 수집 완료!")

    print("\n[데이터 크기 확인]")
    print("X_train:", x_train.shape)
    print("y_train:", y_train.shape)
    print("X_test:", x_test.shape)
    print("y_test:", y_test.shape)

    x_train_flat = x_train.reshape(60000, 784)
    x_test_flat = x_test.reshape(10000, 784)

    train_df = pd.DataFrame(x_train_flat)
    test_df = pd.DataFrame(x_test_flat)

    train_df["label"] = y_train
    test_df["label"] = y_test

    print("\n[데이터 확인]")
    print(train_df.head())

    pixel_columns = train_df.columns[:-1]

    train_df[pixel_columns] = (
        train_df[pixel_columns].astype("float32") / 255.0
    )

    test_df[pixel_columns] = (
        test_df[pixel_columns].astype("float32") / 255.0
    )

    print("\n데이터 전처리 완료!")

    print("\n[숫자별 데이터 개수]")
    number_counts = train_df["label"].value_counts().sort_index()
    print(number_counts)

    number_counts.plot(kind="bar")

    plt.title("MNIST Number Distribution")
    plt.xlabel("Number")
    plt.ylabel("Count")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()

    print("\n[최종 데이터 형태]")
    print("학습 데이터:", train_df.shape)
    print("테스트 데이터:", test_df.shape)

    # 전처리된 데이터 저장
    x_train_processed = train_df.iloc[:, :-1].to_numpy(dtype="float32")
    x_test_processed = test_df.iloc[:, :-1].to_numpy(dtype="float32")

    np.savez(
        "mnist_data.npz",
        X_train=x_train_processed,
        y_train=y_train,
        X_test=x_test_processed,
        y_test=y_test
    )

    print("\nMNIST 데이터 파일 저장 완료!")
    print("파일 저장 위치:", os.path.abspath("mnist_data.npz"))
    print("파일 존재 여부:", os.path.exists("mnist_data.npz"))

    print("\n모든 데이터 처리 완료!")


if __name__ == "__main__":
    main()