from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

required_files = [
    "shop_main.py",
    "requirements.txt",
    "templates/index.html",
    "static/css/style.css"
]


def check_files():
    print("AXIP 홈페이지 파일 검사")
    print("-" * 30)

    all_found = True

    for filename in required_files:
        file_path = BASE_DIR / filename

        if file_path.is_file():
            print(f"[OK] {filename}")
        else:
            print(f"[ERROR] {filename}")
            all_found = False

    if all_found:
        print("모든 필수 파일이 준비되었습니다.")
    else:
        print("누락된 파일이 있습니다.")

    return all_found


if __name__ == "__main__":
    success = check_files()
    raise SystemExit(0 if success else 1)