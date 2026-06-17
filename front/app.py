import streamlit as st
import requests

st.title("운동 루틴 추천 앱")

st.write("운동 목적과 조건을 입력하면 FastAPI 서버가 추천 루틴을 반환합니다.")

goal = st.selectbox("운동 목적", ["다이어트", "근육 증가", "체력 향상"])
level = st.selectbox("운동 난이도", ["초급", "중급", "고급"])
place = st.selectbox("운동 장소", ["집", "헬스장", "야외"])
days = st.slider("주당 운동 가능 횟수", 1, 7, 3)

if st.button("운동 루틴 추천받기"):
    data = {
        "goal": goal,
        "level": level,
        "place": place,
        "days": days
    }

    response = requests.post("http://127.0.0.1:8000/recommend", json=data)

    if response.status_code == 200:
        result = response.json()

        st.subheader("추천 결과")
        st.write("목적:", result["goal"])
        st.write("난이도:", result["level"])
        st.write("장소:", result["place"])
        st.write("주당 운동 횟수:", result["days"])

        st.subheader("추천 운동 루틴")
        for item in result["routine"]:
            st.write("- " + item)

        st.subheader("추천 이유")
        st.write(result["reason"])

        st.subheader("주의사항")
        st.write(result["tip"])
    else:
        st.error("추천 요청 실패")
