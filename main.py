import os
import urllib.parse
import requests
from dotenv import load_dotenv

# 1. .env 파일 로드
load_dotenv()

def get_defense_news(search_query, display_count=10):
    # 2. 환경 변수에서 API 키 가져오기
    client_id = os.getenv("CLIENT_ID")
    client_secret = os.getenv("CLIENT_SECRET")

    # 키가 제대로 로드되지 않았을 경우 예외 처리
    if not client_id or not client_secret:
        print("에러: .env 파일에서 API 키를 찾을 수 없습니다.")
        return

    # 3. 검색어 인코딩 및 URL 설정
    # '국방' 키워드를 기본으로 하되, 사용자가 보낸 쿼리를 조합
    encoded_query = urllib.parse.quote(search_query)
    url = f"https://openapi.naver.com/v1/search/news.json?query={encoded_query}&display={display_count}&sort=date"

    # 4. 헤더 설정
    headers = {
        "X-Naver-Client-Id": client_id,
        "X-Naver-Client-Secret": client_secret
    }

    try:
        # 5. API 요청 보내기
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            items = data.get('items', [])
            
            if not items:
                print("검색 결과가 없습니다.")
                return

            print(f"--- '{search_query}' 관련 최신 뉴스 {len(items)}건 ---")
            for idx, item in enumerate(items, 1):
                # HTML 태그 제거 (<b> 등)
                title = item['title'].replace("<b>", "").replace("</b>", "").replace("&quot;", '"')
                link = item['originallink']
                pub_date = item['pubDate']
                
                print(f"{idx}. [{pub_date}] {title}")
                print(f"   링크: {link}\n")
                
        else:
            print(f"API 요청 실패 (상태 코드: {response.status_code})")
            print(f"메시지: {response.text}")

    except Exception as e:
        print(f"네트워크 오류 발생: {e}")

# 실행부
if __name__ == "__main__":
    # 원하는 국방 관련 키워드로 호출해보세요.
    get_defense_news("국방 OR '방위산업' OR 'K-방산'", display_count=30)