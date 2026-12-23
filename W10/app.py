import streamlit as st

name = st.text_input("請輸入姓名")
if name:
    st.write(f"Hello,{name}!")

    option = st.selectbox("請選擇一個選項:", ["國文", "英文", "數學"])
    if option:
        st.write(f"你選擇的科目是: {option}")

    mode = st.radio("分析模式:", ["高於門檻", "低於門檻"])
    if mode:
        st.write(f"你選擇的分析模式是: {mode}")

    threshold = st.slider("分數門檻:", 0, 100, 60)
    if threshold >= 60:
        st.write(f"你設定的分數門檻是: {threshold}")
        st.balloons()
    else:
        st.warning(f"你設定的分數門檻是: {threshold}")
        st.snow()

    show_only = st.checkbox("只顯示符合條件的學生")
    if show_only:
        st.write("只顯示符合條件的學生")


import streamlit as st

scores = [
    {"name": "小安", "subject": "數學", "score": 85},
    {"name": "小華", "subject": "數學", "score": 58},
    {"name": "小美", "subject": "英文", "score": 92},
    {"name": "小傑", "subject": "英文", "score": 65},
]

st.title("互動式成績查詢")
name = st.text_input("輸入姓名關鍵字")
subject = st.selectbox("選擇科目", ["全部", "數學", "英文"])
threshold = st.slider("最低分數", 0, 100, 60)

if st.button("查詢"):  # 如果刪此行，下面減縮排，會發生什麼事？
    result = []  # 準備一個空籃子
    for item in scores:
        if subject != "全部" and item["subject"] != subject:
            continue
        if name and name not in item["name"]:
            continue
        if item["score"] >= threshold:
            result.append(item)  # 放進籃子裡
    st.write("符合條件的資料：")
    if result:
        st.write(result)
    else:
        st.warning("沒有符合條件的資料")
