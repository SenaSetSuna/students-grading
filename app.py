import streamlit as st
import pandas as pd

# 1. Grading Logic
def calculate_grade(avg):
    if avg >= 90: return "A"
    elif avg >= 80: return "B"
    elif avg >= 70: return "C"
    elif avg >= 60: return "D"
    return "E"

# 2. Data Persistence
if 'df' not in st.session_state:
    st.session_state.df = pd.DataFrame({
        "Student Name": ["Hasto", "Bagas", "Ridwan", "Timbul", "Zacky"],
        "Tugas": [100, 81, 75, 58, 92],
        "UTS": [100, 82, 70, 60, 90],
        "UAS": [100, 80, 80, 55, 95],
        "Grade": ["A", "B", "C", "D", "A"]
    })

# 3. Authentication Logic
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

# --- SIDEBAR ---
st.sidebar.title("🔐 System Access")

if not st.session_state.logged_in:
    input_user = st.sidebar.text_input("Username")
    input_pass = st.sidebar.text_input("Password", type="password")
    if st.sidebar.button("Login"):
        if input_user == "admin" and input_pass == "admin":
            st.session_state.logged_in = True
            st.rerun()
        else:
            st.sidebar.error("Invalid credentials")
else:
    st.sidebar.success("Logged in as Admin")
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.rerun()

# --- MAIN INTERFACE ---
st.title("🎓 Student Score System")

# THE GLOBAL TOGGLE (Available to everyone)
show_full_scores = st.toggle("👁️ Show Detailed Scores (Tugas, UTS, UAS)")

if st.session_state.logged_in:
    st.subheader("🛠️ Admin Control Panel")
    
    # CRUD: CREATE
    with st.expander("➕ Add New Student"):
        with st.form("add_form", clear_on_submit=True):
            name = st.text_input("Full Name")
            c1, c2, c3 = st.columns(3)
            t = c1.number_input("Tugas", 0, 100, 0)
            u = c2.number_input("UTS", 0, 100, 0)
            a = c3.number_input("UAS", 0, 100, 0)
            if st.form_submit_button("Add Student"):
                if name:
                    avg = (t + u + a) / 3
                    new_student = pd.DataFrame({
                        "Student Name": [name], "Tugas": [t], 
                        "UTS": [u], "UAS": [a], "Grade": [calculate_grade(avg)]
                    })
                    st.session_state.df = pd.concat([st.session_state.df, new_student], ignore_index=True)
                    st.rerun()

    # CRUD: UPDATE & DELETE
    st.write("### Manage Database")
    edited_df = st.data_editor(
        st.session_state.df,
        num_rows="dynamic",
        hide_index=True,
        key="admin_editor"
    )

    if not edited_df.equals(st.session_state.df):
        edited_df["Grade"] = edited_df[["Tugas", "UTS", "UAS"]].mean(axis=1).apply(calculate_grade)
        st.session_state.df = edited_df
        st.rerun()

else:
    # --- PUBLIC VIEW ---
    st.subheader("Student Grade Report")
    
    if show_full_scores:
        # Show everything (Names, Scores, and Grades)
        st.table(st.session_state.df)
    else:
        # Show only Names and Grades
        st.table(st.session_state.df[["Student Name", "Grade"]])
    
    st.info("💡 Log in as admin to edit student data.")