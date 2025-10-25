import pandas as pd
import plotly.express as px
import streamlit as st
from sklearn.linear_model import LinearRegression
import numpy as np

st.title("Student Performance Analysis")
# st.info("  Student Performance Dashboard",icon="📊")
st.markdown("""
    <div style='background-color:#f0f0f5; padding:20px; border-radius:10px;'>
        <h2 style='color:#003399;'>🎓 Student Performance Dashboard</h2>
        <p>Track progress and get smart learning paths</p>
    </div>
""", unsafe_allow_html=True)



st.markdown("""
<div style='background-color:#f0f0f5; padding:15px; border-radius:10px;'>
<h3 style='color:#003399;'>📄 CSV Upload Instructions</h3>
<p>To use the dashboard, your CSV file must contain the following columns:</p>
</div>
""", unsafe_allow_html=True)

# Define column guide as a DataFrame
column_guide = pd.DataFrame({
    "Column Name": ["StudentID", "Name", "Gender", "AttendanceRate", "study_hours", 
                    "PreviousGrade", "subject", "exam_type", "marks"],
    "Data Type / Format": ["STRING", "STRING", "STRING", "FLOAT (0–100)", "FLOAT", 
                           "FLOAT", "STRING", "STRING", "FLOAT (0–100)"],
    "Description / Example": ["Unique ID, e.g., S001", 
                              "student name, e.g., Tanvi Shah", 
                              "Male / Female / Other", 
                              "Attendance %, e.g., 85.5", 
                              "Avg. study hours per week, e.g., 4.5", 
                              "Previous grade, e.g., 67", 
                              "Subject name, e.g., Mathematics", 
                              "Exam type, e.g., Unit Test", 
                              "Marks obtained, e.g., 78"]
})

# Display as a table
st.table(column_guide)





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

    tab1,tab2,tab3,tab4,tab5=st.tabs(["Student Profile Summary","Grades Visualization","Attendance Analysis","Comparison Analysis","Performance Prediction"],)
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
            return "❗ Revise the topic."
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
     col2.metric("📈 Avg. PreviousGrade", f"{df['PreviousGrade'].mean():.1f}")
     st.info("Attendance Rate vs Score",icon="📊")
     fig1=px.scatter(df,x="AttendanceRate",y="PreviousGrade",size="PreviousGrade",hover_name="Name")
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
     low_att=df[df["AttendanceRate"]<60][["Name","AttendanceRate","PreviousGrade"]]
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

        
    
    with tab4:
       
    # Dropdown: select student
     student_name = st.selectbox("Select Student", df["Name"].unique(),key="student_select")

    # Filter data for selected student
     student_df = df[df["Name"] == student_name]

    # Dropdown: select subject
     subject_name = st.selectbox("Select Subject", student_df["subject"].unique(),key="subject_select")

    # Filter for selected subject
     subject_df = student_df[student_df["subject"] == subject_name]

     if subject_df.empty:
        st.warning("No data available for this student and subject.")
     else:
        # Optional: Define custom exam order if needed
        exam_order = ["Unit Test", "Midterm"]
        subject_df['exam_type'] = pd.Categorical(subject_df['exam_type'], categories=exam_order, ordered=True)
        subject_df = subject_df.sort_values('exam_type')

        # Line chart: Performance over exams
        fig = px.line(subject_df, x='exam_type', y='PreviousGrade',
                      markers=True,
                      title=f"{student_name} - {subject_name} Performance Over Exams",
                      labels={'exam_type': 'Exam', 'PreviousGrade': 'PreviousGrade'})
        st.plotly_chart(fig, use_container_width=True)






    with tab5:
     st.subheader("🎯 Performance Prediction")
    #  if "AttendanceRate" in df.columns and "PreviousGrade" in df.columns and "Score" in df.columns:
    #     model = LinearRegression()
    #     X = df[["AttendanceRate", "PreviousGrade"]]
    #     y = df["Score"]
    #     model.fit(X, y)

    #     selected_student = st.selectbox("Select Student", df["Name"].unique())
    #     s = df[df["Name"] == selected_student].iloc[0]
    #     predicted_score = model.predict([[s["AttendanceRate"], s["PreviousGrade"]]])[0]
    #     st.success(f"📊 Predicted Next Score for {selected_student}: **{predicted_score:.2f}**")

    #     if predicted_score < 50:
    #         st.warning("🚨 Needs improvement — focus on attendance and concept clarity.")
    #     elif predicted_score < 70:
    #         st.info("⚠️ Average performance — try increasing study hours.")
    #     else:
    #         st.success("✅ Excellent progress — keep it up!")
     np.random.seed(42)
     df_train = df.copy()
    # df_train['marks'] = round(
    #     50 + df_train['AttendanceRate']*0.2 + df_train['PreviousGrade']*0.5 + df_train['StudyHours']*2 + np.random.normal(0,5,len(df_train)),
    #     2
    # )
    # Generate marks as training labels capped at 100
     df_train['marks'] = np.clip(
        50 + df_train['AttendanceRate']*0.3 + df_train['PreviousGrade']*0.4 + df_train['StudyHours']*3 + np.random.normal(0,5,len(df_train)),
        0, 100
     )


     model = LinearRegression()
     model.fit(df_train[['AttendanceRate','PreviousGrade','StudyHours']], df_train['marks'])

    # Select student
     student_name = st.selectbox("Select Student", df['Name'].unique(), key="pred_student")
     student_row = df[df['Name']==student_name].iloc[0]

    # Predict final exam marks
     predicted_score = model.predict([[student_row['AttendanceRate'], student_row['PreviousGrade'], student_row['StudyHours']]])[0]
    
     predicted_score = max(0, min(predicted_score, 100))

     st.success(f"📊 Predicted Final Exam Marks for {student_name}: **{predicted_score:.2f}**")

    # # Show predicted marks per subject
    # student_subjects = df[df['Name']==student_name].copy()
    # student_subjects['predicted_marks'] = student_subjects.apply(
    #     lambda x: model.predict([[x['AttendanceRate'], x['PreviousGrade'], x['StudyHours']]])[0], axis=1
    # )

    # fig = px.bar(
    #     student_subjects,
    #     x='subject',
    #     y='predicted_marks',
    #     color='subject',
    #     title=f"Predicted Final Exam Marks for {student_name} per Subject",
    #     labels={'predicted_marks':'Predicted Marks'}
    # )
    # st.plotly_chart(fig, use_container_width=True)