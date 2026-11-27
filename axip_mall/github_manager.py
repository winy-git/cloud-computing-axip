from pathlib import Path
import hashlib
import requests

# GitHub 저장소 설정
OWNER = "winy-git"
REPO = "cloud-computing-axip"
BRANCH = "main"

API_BASE = (
    f"https://api.github.com/repos/{OWNER}/{REPO}"
)

# 현재 Python 파일이 있는 디렉터리
BASE_DIR = Path(__file__).resolve().parent

# 다운로드할 파일의 GitHub 저장소 내 경로
FILE_PATH = "axip_mall/front_page/shop_main.py"

# 비교할 로컬 파일
LOCAL_FILE = BASE_DIR / "front_page" / "shop_main.py"

# 다운로드 저장 위치
DOWNLOAD_DIR = BASE_DIR / "downloaded_files"

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "axip-mall-learning"
}


def get_file_info(file_path):
    """GitHub에 저장된 파일 정보 조회"""
    url = f"{API_BASE}/contents/{file_path}"

    response = requests.get(
        url,
        headers=HEADERS,
        params={"ref": BRANCH},
        timeout=15
    )

    response.raise_for_status()
    data = response.json()

    if not isinstance(data, dict):
        raise ValueError("파일 경로가 아닙니다.")

    if data.get("type") != "file":
        raise ValueError("일반 파일이 아닙니다.")

    return data


def get_remote_bytes(file_path):
    """GitHub 파일의 실제 내용 다운로드"""
    info = get_file_info(file_path)

    download_url = info.get("download_url")

    if not download_url:
        raise ValueError("다운로드 URL이 없습니다.")

    response = requests.get(
        download_url,
        headers=HEADERS,
        timeout=30
    )

    response.raise_for_status()
    return response.content


def download_file():
    """GitHub 파일을 로컬 PC에 저장"""
    content = get_remote_bytes(FILE_PATH)

    DOWNLOAD_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    target = DOWNLOAD_DIR / "shop_main.py"
    target.write_bytes(content)

    print(f"다운로드 완료: {target}")


def check_latest_commit():
    """GitHub 최신 커밋 조회"""
    url = f"{API_BASE}/commits/{BRANCH}"

    response = requests.get(
        url,
        headers=HEADERS,
        timeout=15
    )

    response.raise_for_status()
    data = response.json()

    print("최신 커밋 정보")
    print("커밋 SHA:", data["sha"])
    print(
        "메시지:",
        data["commit"]["message"]
    )
    print(
        "작성 시각:",
        data["commit"]["author"]["date"]
    )


def check_file_changes():
    """로컬 파일과 GitHub 파일 비교"""
    if not LOCAL_FILE.exists():
        print("로컬 파일이 없습니다.")
        return

    local_bytes = LOCAL_FILE.read_bytes()
    remote_bytes = get_remote_bytes(FILE_PATH)

    local_hash = hashlib.sha256(
        local_bytes
    ).hexdigest()

    remote_hash = hashlib.sha256(
        remote_bytes
    ).hexdigest()

    if local_hash == remote_hash:
        print("두 파일의 내용이 동일합니다.")
    else:
        print("두 파일의 내용이 다릅니다.")
        print("로컬 SHA256:", local_hash)
        print("GitHub SHA256:", remote_hash)


def main():
    while True:
        print("\n=== GitHub 관리 프로그램 ===")
        print("1. GitHub 파일 다운로드")
        print("2. 최신 커밋 확인")
        print("3. 로컬 파일과 GitHub 파일 비교")
        print("0. 종료")

        choice = input("메뉴 선택: ").strip()

        try:
            if choice == "1":
                download_file()
            elif choice == "2":
                check_latest_commit()
            elif choice == "3":
                check_file_changes()
            elif choice == "0":
                print("프로그램을 종료합니다.")
                break
            else:
                print("올바른 메뉴를 선택하세요.")

        except requests.RequestException as error:
            print("GitHub 통신 오류:", error)
        except (ValueError, KeyError) as error:
            print("데이터 처리 오류:", error)
        except OSError as error:
            print("파일 처리 오류:", error)


if __name__ == "__main__":
    main()
