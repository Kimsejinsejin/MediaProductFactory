from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from dotenv import load_dotenv, find_dotenv
import google.generativeai as genai

# 환경 변수 로드
load_dotenv(find_dotenv())

app = FastAPI(title="Media Product Factory API", version="1.0")

# Gemini API 설정
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)

class KeywordRequest(BaseModel):
    keyword: str

@app.get("/")
def read_root():
    return {"status": "success", "message": "Media Product Factory Backend is running"}

@app.post("/generate_script")
def generate_script(req: KeywordRequest):
    # 환경 변수 강제 리로드 (사용자가 .env를 방금 수정했을 수 있으므로)
    load_dotenv(find_dotenv(), override=True)
    current_key = os.getenv("GEMINI_API_KEY")
    
    if not current_key or current_key == "your_gemini_api_key_here":
        raise HTTPException(status_code=500, detail="Gemini API Key is missing in .env")
    
    try:
        genai.configure(api_key=current_key)
        # 향후 모델을 gemini-3.8-flash 등으로 변경 가능
        model = genai.GenerativeModel('gemini-3.5-flash') 
        prompt = f"""
        당신은 유튜브 쇼츠, 인스타그램 릴스, 틱톡에서 조회수를 떡상시키는 전문 콘텐츠 기획자입니다.
        주어진 키워드에 대해 30초 분량의 숏폼 스크립트를 작성해주세요.
        - 초반 3초에 이목을 끄는 훅(Hook) 필수
        - 간결하고 임팩트 있는 문장 사용
        
        키워드: {req.keyword}
        """
        response = model.generate_content(prompt)
        return {"keyword": req.keyword, "script": response.text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
