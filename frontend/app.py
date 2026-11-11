import streamlit as st
import requests

st.set_page_config(page_title="1인 미디어 제작 공장", layout="wide")

st.title("🎬 1인 미디어 제작 공장 (Shorts/Reels)")
st.write("키워드만 입력하면 대본부터 영상 편집까지 원클릭으로 진행됩니다.")

# 백엔드 API 주소 (로컬)
API_URL = "http://127.0.0.1:8000"

st.header("Step 1: 아이디어 및 스크립트 기획")
keyword = st.text_input("콘텐츠 키워드를 입력하세요 (예: 직장인 다이어트, 주식 단타 요령)", "")

if st.button("대본 자동 생성 (Gemini)"):
    if keyword:
        with st.spinner("Gemini API가 대본을 작성 중입니다..."):
            try:
                response = requests.post(f"{API_URL}/generate_script", json={"keyword": keyword})
                if response.status_code == 200:
                    data = response.json()
                    st.success("대본이 성공적으로 생성되었습니다!")
                    st.text_area("생성된 스크립트", data['script'], height=300)
                else:
                    st.error(f"오류 발생: {response.text}")
            except Exception as e:
                st.error(f"백엔드 서버에 연결할 수 없습니다. FastAPI 서버가 실행 중인지 확인하세요. ({str(e)})")
    else:
        st.warning("키워드를 먼저 입력해주세요.")

st.divider()
st.info("다음 단계 (이미지 생성, 오디오 합성, 비디오 제작)는 순차적으로 업데이트될 예정입니다.")
