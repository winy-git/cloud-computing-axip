from flask import Flask, render_template, jsonify

app = Flask(__name__)

# 쇼핑몰 상품 데이터
products = [
    {
        "id" : 1,
        "name" : "노트북",
        "price" : 890000,
        "description" : "학습 및 업무용 노트북",
    },
    {
        "id" : 1,
        "name" : "키보드",
        "price" : 45000,
        "description" : "편리한 무선 키보드",
    },
    {
        "id" : 3,
        "name" : "마우스",
        "price" : 25000,
        "description" : "정밀한 무선 마우스",
    },
    {
        "id": 4,
        "name": "모니터",
        "price": 230000,
        "description": "27인치 모니터"
    }
]

@app.route("/")
def home():
    return render_template(
        "index.html",
        shop_name="AXIP 쇼핑몰",
        products=products
    )

@app.route("/health")
def health():
    return jsonify({
        "status": "ok",
        "service": "axip-mall"
    })


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )