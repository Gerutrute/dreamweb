import streamlit as st

# 제목
st.title("아주 간단한 Streamlit 앱")

# 텍스트 입력 받기
name = st.text_input("이름을 입력하세요:")

# 버튼
if st.button("확인"):
    st.write(f"안녕하세요, {name}님! 👋")