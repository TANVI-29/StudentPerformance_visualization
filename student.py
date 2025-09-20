import pandas as pd
import plotly.express as px
import streamlit as st

st.title("Student Performance Analysis")
# st.info("  Student Performance Dashboard",icon="📊")
st.markdown("""
    <div style='background-color:#f0f0f5; padding:20px; border-radius:10px;'>
        <h2 style='color:#003399;'>🎓 Student Performance Dashboard</h2>
        <p>Track progress and get smart learning paths</p>
    </div>
""", unsafe_allow_html=True)

data=st.file_uploader("Upload file (csv/xlsx/json/pkl)", type=["csv", "xlsx", "json","pkl"])
if data is not None:
    if data.name.endswith('.csv'):
        df = pd.read_csv(data)
    elif data.name.endswith('.xlsx'):
        df = pd.read_excel(data)
    elif data.name.endswith('.json'):
        df = pd.read_json(data)
    elif data.name.endswith('.pkl'):
        df = pd.read_pickle(data)
    
    st.dataframe(df)
    st.info("file is uploaded successfully",icon="✅")

    tab1,tab2,tab3,tab4=st.tabs(["Student Profile Summary","Grades Visualization","Attendance Analysis","Comparison Analysis"],)
    with tab1:
        st.subheader("Student Profile Summary")
        st.write(f"Total Students: {df.shape[0]}")
        st.write(f"Total Features: {df.shape[1]}")
        st.write("Features:", list(df.columns))
        st.dataframe(df.describe())

        st.markdown("""
          <style>
           .big-font {
             font-size:30px !important;
             color: darkblue;
            }
          </style>
          <p class="big-font">🔥 Smart Learning Path Recommendation</p>
          """, unsafe_allow_html=True)
    

        student_name=st.selectbox(f"Student",df["Name"].values)
        student_row = df[df["Name"] == student_name].iloc[0]
        Grade=st.write(f"Grade: { student_row ['PreviousGrade']}")
        def recommend_topic(Grade):
          if Grade < 50:
            return "❗ Revise the current topic."
          elif 50 <= Grade < 70:
            return "⚠️ Optional revision recommended."
          else:
            return "✅ Proceed to the next subject."
     
    
        recommended = recommend_topic(student_row['PreviousGrade'])
        st.success(f"🎯 Recommended Learning Path: **{recommended}**")

    with tab3:
     st.subheader("📈 Attendance vs Performance Analysis")
     col1, col2 = st.columns(2)
     col1.metric("📉 Avg. Attendance", f"{df['AttendanceRate'].mean():.1f}%")
     col2.metric("📈 Avg. Score", f"{df['Score'].mean():.1f}")
     st.info("Attendance Rate vs Score",icon="📊")
     fig1=px.scatter(df,x="AttendanceRate",y="Score",size="Score",hover_name="Name")
     st.plotly_chart(fig1, use_container_width=True)
    #  data=df["AttendanceRate"].value_counts().sort_index()
    #  fig2=px.bar(data,x=data.index,y=data.values)
    #  st.plotly_chart(fig2, use_container_width=True)
     df["Attendance Level"] = pd.cut(df["AttendanceRate"],
                                bins=[0, 60, 80, 100],
                                labels=["Low (<60%)", "Medium (60-80%)", "High (>80%)"])

     att_dist = df["Attendance Level"].value_counts().sort_index()
     st.info("Student Attendance Distribution")
     fig2 = px.bar(att_dist, x=att_dist.index, y=att_dist.values,
              labels={'x': "Attendance Category", 'y': "Number of Students"},
              color=att_dist.index)
     st.plotly_chart(fig2, use_container_width=True)
     st.info("Students with Low Attendance",icon="🚨")
     low_att=df[df["AttendanceRate"]<60][["Name","AttendanceRate","Score"]]
     st.dataframe(low_att,use_container_width=True)
    
    # with tab4:
    #  st.subheader("📅 Performance Over Time")
    #  df['Date'] = pd.to_datetime(df['Date'])
    #  selected_student = st.selectbox("🧑 Select Student", df["Name"].unique())
    #  stu_df=df[df["Name"]==selected_student].sort_values('Date')
    #  fig1=px.line(stu_df,x="Date",y="Score")
    #  st.plotly_chart(fig1,use_container_width=True)
    #  fig2=px.scatter(stu_df,x="TimeSpentMinutes",y="Score",size="StudyHoursPerWeek", color="Topic",
    #                   hover_data=["Date"])
    #  st.plotly_chart(fig2,use_container_width=True)