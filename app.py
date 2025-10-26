import streamlit as st
from pathlib import Path

st.set_page_config(page_title="급식 섭취율 분석", layout="wide")

# app.py 기준으로 파일 경로 잡기 (Cloud에서도 안전)
HERE = Path(__file__).parent
HTML_PATH = HERE / "microplastic-intake-webapp.html"

if not HTML_PATH.exists():
    st.error(f"HTML 파일을 찾을 수 없습니다: {HTML_PATH}")
    st.stop()

st.title("급식 섭취율 분석 웹앱 (HTML 기반)")
html_code = HTML_PATH.read_text(encoding="utf-8")
st.components.v1.html(html_code, height=900, scrolling=True)

