from flask import Flask, render_template, abort
from waitress import serve

app = Flask(__name__)

# 1. 쇼핑몰 기본 정보
SHOP_NAME = "AXIP 쇼핑몰"

# 2. 상품 데이터
PRODUCTS = [
    {
        "id": 1,
        "name": "노트북",
        "price": 790000,
        "stock": 0,
        "description": "업무 및 프로그래밍용 노트북입니다."
    },
    {
        "id": 2,
        "name": "키보드",
        "price": 45000,
        "stock": 25,
        "description": "편안한 타이핑을 위한 키보드입니다."
    },
    {
        "id": 3,
        "name": "마우스",
        "price": 25000,
        "stock": 0,
        "description": "정밀한 작업을 위한 무선 마우스입니다."
    }
]


# 3. 메인 홈페이지
@app.route("/")
def home():
    return render_template(
        "index.html",
        shop_name=SHOP_NAME,
        products=PRODUCTS,
        product_count=len(PRODUCTS)
    )


# 4. 상품 목록 페이지
@app.route("/products")
def products():
    return render_template(
        "products.html",
        shop_name=SHOP_NAME,
        products=PRODUCTS
    )


# 5. 상품 상세 페이지
@app.route("/products/<int:product_id>")
def product_detail(product_id):

    product = next(
        (p for p in PRODUCTS if p["id"] == product_id),
        None
    )

    if product is None:
        abort(404)

    return render_template(
        "product_detail.html",
        shop_name=SHOP_NAME,
        product=product
    )


# 6. 존재하지 않는 페이지 처리
@app.errorhandler(404)
def page_not_found(error):
    return render_template(
        "404.html",
        shop_name=SHOP_NAME
    ), 404


# 7. Waitress 웹 서버 실행
if __name__ == "__main__":
    print("AXIP 쇼핑몰 웹 서버를 시작합니다.")
    print("http://127.0.0.1:8000")

    serve(
        app,
        host="0.0.0.0",
        port=8000,
        threads=4
    )