import streamlit as st
from PIL import Image

# 임의의 이미지(파란색 배경에 흰색 원) 생성
def create_sample_image():
    img = Image.new("RGB", (900, 400), color=(30, 90, 200))
    circle = Image.new("L", (300, 300))
    for x in range(300):
        for y in range(300):
            if (x-150)**2 + (y-150)**2 < 140**2:
                circle.putpixel((x, y), 255)
    img.paste((255, 255, 255), (300, 50), circle)
    return img

st.set_page_config(page_title="AIoT 회사 홈페이지", layout="wide")

# 헤더
st.markdown("""
    <h1 style='text-align: center; color: #1e5ac8;'>AIoT로 혁신하는 스마트 세상</h1>
    <h3 style='text-align: center; color: #333;'>TechTech Inc.</h3>
""", unsafe_allow_html=True)

# 임의 이미지 생성 및 표시
img = create_sample_image()
st.image(img, caption="AIoT로 연결되는 미래", use_column_width=True)

# 회사 소개
st.header("회사 소개")
st.write("""
저희 TechTech Inc.는 AI와 IoT 기술을 융합하여 스마트 팩토리, 스마트 홈, 스마트 시티 등 다양한 분야에서 혁신적인 솔루션을 제공합니다.
""")

# AIoT 주요 서비스
st.header("AIoT 주요 서비스")
col1, col2, col3 = st.columns(3)
with col1:
    st.subheader("스마트 센서 네트워크")
    st.write("실시간 데이터 수집 및 모니터링")
with col2:
    st.subheader("실시간 데이터 분석")
    st.write("AI 기반 데이터 분석 및 예측")
with col3:
    st.subheader("지능형 자동화 시스템")
    st.write("효율적인 자동화 및 제어")

# 문의하기
st.header("문의하기")
st.write("이메일: contact@techtech.com")
