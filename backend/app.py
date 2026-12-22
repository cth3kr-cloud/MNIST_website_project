
import os
import sys

from flask import Flask, request, jsonify
from flask_cors import CORS
from PIL import Image
import numpy as np

# AI 폴더의 predict.py 연결
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AI_DIR = os.path.join(BASE_DIR, "ai")
sys.path.append(AI_DIR)

from predict import predict as ai_predict

app = Flask(__name__)
CORS(app)


def preprocess_image(file):
    image = Image.open(file).convert("L")
    image = image.resize((28, 28))

    image = np.array(image).astype("float32") / 255.0

    # MNIST 학습 데이터와 명암 방향 맞추기
    image = 1.0 - image

    # AI 모델 입력 형태로 변환
    image = image.reshape(1, 784)

    return image


@app.route("/predict", methods=["POST"])
def predict():

    if "image" not in request.files:
        return jsonify({
            "error": "이미지 파일이 없습니다."
        }), 400

    file = request.files["image"]

    if file.filename == "":
        return jsonify({
            "error": "이미지가 선택되지 않았습니다."
        }), 400

    try:
        image = preprocess_image(file)

        # 학습된 AI 모델로 숫자 예측
        predicted_labels, probabilities = ai_predict(image)

        predicted_digit = int(predicted_labels[0])
        
        print("입력 이미지 최솟값:", image.min())
        print("입력 이미지 최댓값:", image.max())
        print("예측 확률:", probabilities[0])
        print("예측 숫자:", predicted_digit)
        return jsonify({
            "prediction": predicted_digit
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
