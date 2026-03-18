import os
import urllib.parse
import requests
from dotenv import load_dotenv

load_dotenv()

CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
HEADERS = {
    "X-Naver-Client-Id": CLIENT_ID,
    "X-Naver-Client-Secret": CLIENT_SECRET
}

def get_image_url(query):
    """제목을 기반으로 관련 이미지를 1개 가져오는 함수"""
    encoded_query = urllib.parse.quote(query)
    # 이미지 검색 API (결과 1개만 요청)
    url = f"https://openapi.naver.com/v1/search/image?query={encoded_query}&display=1&sort=sim"
    
    try:
        res = requests.get(url, headers=HEADERS)
        if res.status_code == 200:
            items = res.json().get('items', [])
            if items:
                return items[0]['link']  # 첫 번째 이미지 링크 반환
    except Exception:
        pass
    return "https://via.placeholder.com/150" # 이미지 없을 때 기본 이미지

def get_defense_news_with_images(keyword):
    encoded_keyword = urllib.parse.quote(keyword)
    url = f"https://openapi.naver.com/v1/search/news.json?query={encoded_keyword}&display=5&sort=date"

    response = requests.get(url, headers=HEADERS)
    
    if response.status_code == 200:
        news_items = response.json().get('items', [])
        final_results = []

        for item in news_items:
            clean_title = item['title'].replace("<b>", "").replace("</b>", "").replace("&quot;", '"')
            link = item['originallink']
            
            # 제목을 키워드로 이미지 검색 호출
            thumbnail = get_image_url(clean_title)
            
            news_data = {
                "title": clean_title,
                "link": link,
                "thumbnail": thumbnail,
                "pubDate": item['pubDate']
            }
            final_results.append(news_data)
            
            # 터미널 확인용 출력
            print(f"제목: {clean_title}")
            print(f"이미지: {thumbnail}")
            print(f"이동링크: {link}\n")
            
        return final_results

if __name__ == "__main__":
    print("--- 프로그램이 정상적으로 시작되었습니다 ---")
    keyword = "국방"
    print(f"검색어: {keyword}")
    
    try:
        results = get_defense_news_with_images(keyword)
        if results:
            print(f"--- 최종 결과 {len(results)}건 수집 완료 ---")
        else:
            print("--- 결과가 비어 있습니다. API 응답을 확인하세요 ---")
    except Exception as e:
        print(f"메인 실행부 오류: {e}")