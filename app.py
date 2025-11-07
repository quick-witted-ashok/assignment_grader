# import streamlit as st
# import os
# from pydantic import BaseModel, Field
# from langchain_google_genai import ChatGoogleGenerativeAI
# from dotenv import load_dotenv

# # ---------------------------
# # Load API Key
# # ---------------------------
# load_dotenv()
# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# # ---------------------------
# # Mock Data
# # ---------------------------
# MOCK_COURSES = [{"id": "CS101", "name": "Introduction to Computer Science"}]
# MOCK_ASSIGNMENTS = {
#     "CS101": [{"id": "ASSIGN_01", "title": "Essay: The Impact of AI on Society"}]
# }
# MOCK_SUBMISSIONS = {
#     "ASSIGN_01": [
#         {
#             "student_id": "STUDENT_123",
#             "student_name": "Alex Johnson",
#             "submission_text": """Artificial Intelligence (AI) has profoundly reshaped society. 
# Its impact is seen in automation, which increases efficiency but also raises concerns 
# about job displacement. AI algorithms now power everything from recommendation engines 
# to medical diagnostics, offering unprecedented capabilities. However, we must address 
# ethical challenges like bias in AI models and the potential for misuse in surveillance. 
# The future of AI depends on responsible development and regulation to ensure its benefits 
# are shared by all.""",
#             "rubric": """
# - Clarity (10 pts): Is the main argument clear and easy to follow?
# - Evidence (15 pts): Are claims supported with specific examples?
# - Structure (5 pts): Is the essay well-organized with an introduction, body, and conclusion?
# - Total Points: 30
# """,
#         }
#     ]
# }

# # ---------------------------
# # Pydantic model for structured output
# # ---------------------------
# class GradingOutput(BaseModel):
#     detailed_feedback: str = Field(description="Detailed analysis for each rubric criterion.")
#     summary_feedback: str = Field(description="Concise summary of strengths and improvement areas.")
#     suggested_score: int = Field(description="Suggested numeric score based on rubric analysis.")

# # ---------------------------
# # Streamlit App
# # ---------------------------
# st.set_page_config(page_title="AI Assignment Grader", page_icon="🧠", layout="centered")
# st.title("📘 AI Assignment Grader")
# st.write("Analyze student submissions using **Gemini 2.5 Pro**.")

# # Course selection
# course_ids = [course["id"] for course in MOCK_COURSES]
# selected_course_id = st.selectbox("Select Course", course_ids)

# # Assignment selection
# assignments = MOCK_ASSIGNMENTS.get(selected_course_id, [])
# assignment_ids = [a["id"] for a in assignments]
# selected_assignment_id = st.selectbox("Select Assignment", assignment_ids)

# # Display submissions
# submissions = MOCK_SUBMISSIONS.get(selected_assignment_id, [])
# for submission in submissions:
#     st.subheader(f"Student: {submission['student_name']} ({submission['student_id']})")
#     st.code(submission["submission_text"], language="text")
    
#     if st.button(f"Analyze Submission for {submission['student_name']}"):

#         with st.spinner("Analyzing submission with Gemini 2.5 Pro..."):
#             try:
#                 # Initialize LLM
#                 llm = ChatGoogleGenerativeAI(
#                     model="gemini-2.5-pro",
#                     temperature=0.1,
#                     google_api_key=GOOGLE_API_KEY
#                 )

#                 # Bind structured output
#                 structured_llm = llm.with_structured_output(GradingOutput)

#                 # Combine rubric and submission into a single string prompt
#                 prompt_text = f"""
# Analyze this student's submission based on the rubric below.
# Provide:
# 1. Detailed feedback for each rubric criterion
# 2. A short summary
# 3. Suggested score out of total points

# Rubric:
# {submission['rubric']}

# Submission:
# {submission['submission_text']}
# """

#                 # Invoke the structured LLM with the string prompt
#                 response_model = structured_llm.invoke(prompt_text)

#                 # Display results
#                 st.success("✅ Analysis Complete!")
#                 st.subheader("Detailed Feedback")
#                 st.write(response_model.detailed_feedback)
#                 st.subheader("Summary Feedback")
#                 st.write(response_model.summary_feedback)
#                 st.subheader("Suggested Score")
#                 st.write(response_model.suggested_score)

#             except Exception as e:
#                 st.error(f"❌ Error during analysis: {e}")





# import streamlit as st
# import os
# from pydantic import BaseModel, Field
# from langchain_google_genai import ChatGoogleGenerativeAI
# from dotenv import load_dotenv

# # ---------------------------
# # Load API Key
# # ---------------------------
# load_dotenv()
# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# # ---------------------------
# # Pydantic model for structured output
# # ---------------------------
# class GradingOutput(BaseModel):
#     detailed_feedback: str = Field(description="Detailed analysis for each rubric criterion.")
#     summary_feedback: str = Field(description="Concise summary of strengths and improvement areas.")
#     suggested_score: int = Field(description="Suggested numeric score based on rubric analysis.")

# # ---------------------------
# # Streamlit App
# # ---------------------------
# st.set_page_config(page_title="Dynamic AI Assignment Grader", page_icon="🧠", layout="centered")
# st.title("📘 Dynamic AI Assignment Grader")
# st.write("Analyze student submissions dynamically using **Gemini 2.5 Pro**.")

# # ---------------------------
# # Dynamic Inputs
# # ---------------------------
# course_name = st.text_input("Course Name (e.g., CS101)")
# assignment_name = st.text_input("Assignment Title (e.g., Essay: The Impact of AI)")

# st.subheader("Student Submission")
# student_name = st.text_input("Student Name")
# student_id = st.text_input("Student ID")
# submission_text = st.text_area("Paste student's submission here")

# st.subheader("Grading Rubric")
# rubric_text = st.text_area("Paste the grading rubric here")
# max_marks = st.number_input("Total Marks", min_value=1, value=30)

# # ---------------------------
# # Analysis Button
# # ---------------------------
# if st.button("Analyze Submission"):

#     if not all([course_name, assignment_name, student_name, student_id, submission_text, rubric_text]):
#         st.warning("Please fill in all fields before analyzing.")
#     else:
#         with st.spinner("Analyzing submission with Gemini 2.5 Pro..."):
#             try:
#                 # Initialize LLM
#                 llm = ChatGoogleGenerativeAI(
#                     model="gemini-2.5-pro",
#                     temperature=0.1,
#                     google_api_key=GOOGLE_API_KEY
#                 )

#                 # Bind structured output
#                 structured_llm = llm.with_structured_output(GradingOutput)

#                 # Create prompt dynamically
#                 prompt_text = f"""
# Analyze this student's submission based on the rubric below.
# Provide:
# 1. Detailed feedback for each rubric criterion
# 2. A short summary
# 3. Suggested score out of {max_marks}

# Rubric:
# {rubric_text}

# Submission:
# {submission_text}
# """

#                 # Invoke the structured LLM
#                 response_model = structured_llm.invoke(prompt_text)

#                 # Display results
#                 st.success(f"✅ Analysis Complete for {student_name} ({student_id})!")
#                 st.subheader("Detailed Feedback")
#                 st.write(response_model.detailed_feedback)
#                 st.subheader("Summary Feedback")
#                 st.write(response_model.summary_feedback)
#                 st.subheader("Suggested Score")
#                 st.write(response_model.suggested_score)

#             except Exception as e:
#                 st.error(f"❌ Error during analysis: {e}")


import streamlit as st
import os
from pydantic import BaseModel, Field
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

# ---------------------------
# Load API Key
# ---------------------------
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# ---------------------------
# Pydantic model for structured output
# ---------------------------
class GradingOutput(BaseModel):
    detailed_feedback: str = Field(description="Detailed analysis for each rubric criterion.")
    summary_feedback: str = Field(description="Concise summary of strengths and improvement areas.")
    suggested_score: int = Field(description="Suggested numeric score based on rubric analysis.")

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="AI Assignment Grader",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------
# Custom CSS for sleek look
# ---------------------------
st.markdown("""
<style>
body {
    background-color: #f5f6fa;
}
.main {
    background-color: #ffffff;
    border-radius: 16px;
    padding: 2rem;
    box-shadow: 0 4px 10px rgba(0,0,0,0.05);
}
h1 {
    color: #2b2b52;
    font-weight: 700;
    text-align: center;
    margin-bottom: 0.5rem;
}
h3 {
    color: #2f3640;
}
.stButton>button {
    background-color: #4b7bec;
    color: white;
    border-radius: 8px;
    font-weight: 600;
    padding: 0.6rem 1.2rem;
}
.stButton>button:hover {
    background-color: #3867d6;
    color: #f5f6fa;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------
# Title & Intro
# ---------------------------
st.markdown("<h1>📘 AI Assignment Grader</h1>", unsafe_allow_html=True)
st.write("Leverage **Gemini 2.5 Pro** to automatically analyze student submissions and provide rubric-based evaluations in seconds.")

# ---------------------------
# Sidebar
# ---------------------------
st.sidebar.header("⚙️ Configuration")
course_name = st.sidebar.text_input("Course Name", placeholder="e.g., CS101")
assignment_name = st.sidebar.text_input("Assignment Title", placeholder="e.g., Essay on AI Ethics")
max_marks = st.sidebar.number_input("Total Marks", min_value=1, value=30)
temperature = st.sidebar.slider("Creativity (Temperature)", 0.0, 1.0, 0.1, 0.1)

# ---------------------------
# Input Fields Layout
# ---------------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("🧑‍🎓 Student Info")
    student_name = st.text_input("Student Name", placeholder="e.g., Alex Johnson")
    student_id = st.text_input("Student ID", placeholder="e.g., STUDENT_123")

with col2:
    st.subheader("🧾 Rubric")
    rubric_text = st.text_area("Paste the grading rubric", height=200, placeholder="- Clarity (10 pts): ...\n- Evidence (10 pts): ...")

st.subheader("📄 Student Submission")
submission_text = st.text_area("Paste student's submission", height=250, placeholder="Paste essay or code submission here...")

# ---------------------------
# Analyze Button
# ---------------------------
if st.button("🚀 Analyze Submission"):
    if not all([course_name, assignment_name, student_name, student_id, submission_text, rubric_text]):
        st.warning("⚠️ Please fill in all fields before analyzing.")
    else:
        with st.spinner("Analyzing submission with Gemini 2.5 Pro..."):
            try:
                llm = ChatGoogleGenerativeAI(
                    model="gemini-2.5-pro",
                    temperature=temperature,
                    google_api_key=GOOGLE_API_KEY
                )

                structured_llm = llm.with_structured_output(GradingOutput)

                prompt_text = f"""
Analyze the following student's submission based on the rubric provided.
Provide:
1. Detailed feedback per criterion
2. Summary feedback
3. Suggested score out of {max_marks}

Course: {course_name}
Assignment: {assignment_name}
Student: {student_name} ({student_id})

Rubric:
{rubric_text}

Submission:
{submission_text}
"""

                response = structured_llm.invoke(prompt_text)

                st.success(f"✅ Analysis Complete for {student_name}!")

                st.markdown("### 🧩 Detailed Feedback")
                st.info(response.detailed_feedback)

                st.markdown("### 🧭 Summary Feedback")
                st.write(response.summary_feedback)

                st.markdown("### 🏆 Suggested Score")
                st.metric(label="Score", value=f"{response.suggested_score} / {max_marks}")

            except Exception as e:
                st.error(f"❌ Error during analysis: {e}")


# import streamlit as st
# import os
# from pydantic import BaseModel, Field
# from openai import OpenAI
# from dotenv import load_dotenv

# # ---------------------------
# # Load API Key
# # ---------------------------
# load_dotenv()
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# # Initialize client
# client = OpenAI(api_key=OPENAI_API_KEY)

# # ---------------------------
# # Pydantic model for structured output
# # ---------------------------
# class GradingOutput(BaseModel):
#     detailed_feedback: str = Field(description="Detailed analysis for each rubric criterion.")
#     summary_feedback: str = Field(description="Concise summary of strengths and improvement areas.")
#     suggested_score: int = Field(description="Suggested numeric score based on rubric analysis.")

# # ---------------------------
# # Page Config
# # ---------------------------
# st.set_page_config(page_title="AI Assignment Grader (OpenAI)", page_icon="🧠", layout="wide")

# # ---------------------------
# # Custom CSS
# # ---------------------------
# st.markdown("""
# <style>
# body {
#     background-color: #f5f6fa;
# }
# .main {
#     background-color: #ffffff;
#     border-radius: 16px;
#     padding: 2rem;
#     box-shadow: 0 4px 10px rgba(0,0,0,0.05);
# }
# h1 {
#     color: #2b2b52;
#     font-weight: 700;
#     text-align: center;
# }
# .stButton>button {
#     background-color: #4b7bec;
#     color: white;
#     border-radius: 8px;
#     font-weight: 600;
#     padding: 0.6rem 1.2rem;
# }
# .stButton>button:hover {
#     background-color: #3867d6;
# }
# </style>
# """, unsafe_allow_html=True)

# # ---------------------------
# # Title
# # ---------------------------
# st.markdown("<h1>📘 AI Assignment Grader (OpenAI)</h1>", unsafe_allow_html=True)
# st.write("Analyze student submissions using **GPT-4o** or **GPT-4-turbo** for structured, rubric-based feedback.")

# # ---------------------------
# # Sidebar
# # ---------------------------
# st.sidebar.header("⚙️ Configuration")
# course_name = st.sidebar.text_input("Course Name", placeholder="e.g., CS101")
# assignment_name = st.sidebar.text_input("Assignment Title", placeholder="e.g., Essay on AI Ethics")
# max_marks = st.sidebar.number_input("Total Marks", min_value=1, value=30)
# model_name = st.sidebar.selectbox("Model", ["gpt-4o", "gpt-4-turbo"])
# temperature = st.sidebar.slider("Creativity (Temperature)", 0.0, 1.0, 0.1, 0.1)

# # ---------------------------
# # Inputs
# # ---------------------------
# col1, col2 = st.columns(2)

# with col1:
#     st.subheader("🧑‍🎓 Student Info")
#     student_name = st.text_input("Student Name", placeholder="e.g., Alex Johnson")
#     student_id = st.text_input("Student ID", placeholder="e.g., STUDENT_123")

# with col2:
#     st.subheader("🧾 Rubric")
#     rubric_text = st.text_area("Paste the grading rubric", height=200, placeholder="- Clarity (10 pts): ...\n- Evidence (10 pts): ...")

# st.subheader("📄 Student Submission")
# submission_text = st.text_area("Paste student's submission", height=250, placeholder="Paste essay or code submission here...")

# # ---------------------------
# # Analyze Button
# # ---------------------------
# if st.button("🚀 Analyze Submission"):
#     if not all([course_name, assignment_name, student_name, student_id, submission_text, rubric_text]):
#         st.warning("⚠️ Please fill in all fields before analyzing.")
#     else:
#         with st.spinner("Analyzing submission with OpenAI..."):
#             try:
#                 prompt = f"""
# You are an expert grader. Evaluate the student's submission based on the rubric provided.

# Provide:
# 1. Detailed feedback per rubric criterion
# 2. Summary feedback
# 3. Suggested numeric score (integer) out of {max_marks}

# Course: {course_name}
# Assignment: {assignment_name}
# Student: {student_name} ({student_id})

# Rubric:
# {rubric_text}

# Submission:
# {submission_text}
# """

#                 response = client.chat.completions.create(
#                     model=model_name,
#                     temperature=temperature,
#                     messages=[
#                         {"role": "system", "content": "You are a precise academic grader following rubrics strictly."},
#                         {"role": "user", "content": prompt}
#                     ]
#                 )

#                 result = response.choices[0].message.content

#                 # ---------------------------
#                 # Display Results
#                 # ---------------------------
#                 st.success(f"✅ Analysis Complete for {student_name}!")
#                 st.markdown("### 🧩 Feedback & Evaluation")
#                 st.write(result)

#             except Exception as e:
#                 st.error(f"❌ Error during analysis: {e}")
