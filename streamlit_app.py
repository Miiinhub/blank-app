import streamlit as st

st.title("🎈 나의 데이터 시각화")
st.write(
    "안녕하세요! 통계시간입니다."
)


import streamlit as st
import pandas as pd
import altair as alt

st.title("📊 구글시트 데이터 시각화 (히스토그램 + 상자그림)")

# 원본 구글시트 URL
sheet_url = "https://docs.google.com/spreadsheets/d/1vRFHx5wiaN71AbzEzv7dZKfqR8I398fXyxsr_YwqyyQ/edit?gid=0"

# CSV export URL로 자동 변환
csv_url = sheet_url.replace("/edit?gid=", "/export?format=csv&gid=")

@st.cache_data
def load_data(url):
    return pd.read_csv(url)

try:
    df = load_data(csv_url)
    st.success("✅ 데이터 불러오기 성공!")
    st.dataframe(df)

    # 숫자형 컬럼 탐색
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()

    if len(numeric_cols) == 0:
        st.warning("📌 숫자형 컬럼이 없어서 시각화를 할 수 없어요!")
    else:
        st.subheader("📘 시각화할 숫자 컬럼 선택")
        col = st.selectbox("시각화할 컬럼 선택", numeric_cols)

        # 1) 히스토그램
        st.subheader("📊 히스토그램")
        hist = (
            alt.Chart(df)
            .mark_bar()
            .encode(
                x=alt.X(col, bin=alt.Bin(maxbins=30)),
                y="count()",
                tooltip=[col]
            )
        )
        st.altair_chart(hist, use_container_width=True)

        # 2) 상자그림(Boxplot)
        st.subheader("📦 상자그림(Boxplot)")
        box = (
            alt.Chart(df)
            .mark_boxplot()
            .encode(
                y=col,
                tooltip=[col]
            )
        )
        st.altair_chart(box, use_container_width=True)

except Exception as e:
    st.error("⚠️ 데이터를 불러오는 데 실패했어요. 공유 설정을 확인해주세요!")
    st.error(str(e))
