
import os
import numpy as np

# 1. 현재 predict.py 파일이 있는 폴더 기준으로 모델 불러오기
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "mnist_model.npz")

model = np.load(MODEL_PATH)

W1 = model["W1"]
b1 = model["b1"]

W2 = model["W2"]
b2 = model["b2"]

W3 = model["W3"]
b3 = model["b3"]


# 2. 활성화 함수
def relu(x):
    return np.maximum(0, x)


def softmax(x):
    x = x - np.max(x, axis=1, keepdims=True)
    exp_x = np.exp(x)
    return exp_x / np.sum(exp_x, axis=1, keepdims=True)


# 3. 순전파
def forward(X):
    z1 = X @ W1 + b1
    a1 = relu(z1)

    z2 = a1 @ W2 + b2
    a2 = relu(z2)

    z3 = a2 @ W3 + b3
    y_pred = softmax(z3)

    return y_pred


# 4. 예측
def predict(X):
    y_pred = forward(X)

    predicted_labels = np.argmax(y_pred, axis=1)

    return predicted_labels, y_pred
