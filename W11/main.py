import streamlit as st
import pandas as pd

df = pd.DataFrame(
    {
        "class_name": ["101", "101", "102", "102"],
        "Chinese": [85, 78, 92, 66],
        "English": [90, 82, 88, 70],
        "Math": [76, 88, 95, 60],
    }
)
class_choice = st.sidebar.selectbox("選擇班級", ["全部", "101", "102"])
subject_names = {"國文": "Chinese", "英文": "English", "數學": "Math"}
subject_choice = st.sidebar.selectbox("選擇分析科目", ["國文", "英文", "數學"])
score_column = subject_names[subject_choice]
if class_choice == "全部":
    filtered_df = df.copy()
else:
    filtered_df = df[df["class_name"] == class_choice].copy()
score_columns = ["Chinese", "English", "Math"]
subject_average = (
    filtered_df[score_columns]
    .mean()
    .rename(index={"Chinese": "國文", "English": "英文", "Math": "數學"})
    .rename_axis("科目")
    .reset_index(name="平均分數")
)
st.bar_chart(subject_average, x="科目", y="平均分數")
