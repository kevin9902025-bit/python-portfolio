import streamlit as st
import pandas as pd

scores = pd.DataFrame(
    {"name": ["小安", "小華", "小美", "小傑"], "Math": [85, 58, 92, 65]}
)
total = len(scores)
average = scores["Math"].mean()
lowest = scores["Math"].min()
st.title("簡易成績 Dashboard")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("學生人數", total)
with col2:
    st.metric("平均分數", round(average, 1))
with col3:
    st.metric("最低分", lowest)
