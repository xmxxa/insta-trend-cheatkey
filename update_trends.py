import os
import json
import requests

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
API_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"

keywords = ["여름 린넨 셔츠 코디", "데스크테리어 감성 조명", "성수동 주말 팝업스토어"]

print("🚀 Gemini AI 기반 트렌드 대본 및 이미지 프롬프트 생성 시작...")

new_trends = []

for kw in keywords:
    prompt = f"""
    당신은 인스타 힙한 에디터입니다. 키워드 [{kw}]에 대해 인스타 카드뉴스 5장 대본을 짜주세요.
    추가로, 이 카드뉴스 표지(1장)에 어울리는 트렌디하고 감성적인 이미지를 AI로 생성할 수 있도록 영어 이미지 생성 프롬프트도 작성해 주세요.

    반드시 다음 JSON 구조로만 답변하세요. 다른 설명은 금지합니다.
    {{
      "category": "fashion(또는 stationery, popup, meme 중 선택)",
      "title": "인스타 클릭을 유도하는 제목 (이모지 필수)",
      "desc": "#해시태그가 포함된 카드의 짧은 요약 한 줄",
      "image_prompt": "Midjourney나 DALL-E에 바로 입력할 수 있는 힙하고 고품질의 영어 이미지 생성 프롬프트 문장 (예: 에디토리얼 패션 사진 스타일, 3D 렌더링 스타일 등 상세히 기술)",
      "slides": [
        "[1장/표지] 내용...",
        "[2장/본문] 내용...",
        "[3장/본문] 내용...",
        "[4장/꿀팁] 내용...",
        "[5장/결론] 내용 (📌 포함)"
      ]
    }}
    """
    
    headers = {"Content-Type": "application/json"}
    payload = {"contents": [{"parts": [{"text": prompt}]}]}
    
    response = requests.post(API_URL, headers=headers, json=payload)
    
    if response.status_code == 200:
        try:
            result_text = response.json()['candidates'][0]['content']['parts'][0]['text']
            result_text = result_text.replace("```json", "").replace("```", "").strip()
            data = json.loads(result_text)
            new_trends.append(data)
            print(f"✅ [{kw}] 대본 및 이미지 프롬프트 생성 완료!")
        except Exception as e:
            print(f"❌ JSON 파싱 에러 ({kw}): {e}")
    else:
        print(f"❌ API 호출 실패: {response.status_code}")

if new_trends:
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(new_trends, f, ensure_ascii=False, indent=2)
    print("🎉 data.json 파일 업데이트 성공!")
