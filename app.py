import streamlit as st
import pandas as pd

# flexible page layout
st.set_page_config(page_title="Student Score System", layout="wide")

# Grade Logic
def calculate_grade(avg):
    if avg >= 90: return "A"
    elif avg >= 80: return "B"
    elif avg >= 70: return "C"
    elif avg >= 60: return "D"
    return "E"

# kinda dummy data thing :v
if 'df' not in st.session_state:
    st.session_state.df = pd.DataFrame({
        "NIM": ["210001", "210003", "210005"],
        "Nama Lengkap": ["Hasto", "Zacky", "Ridwan"],
        "Prodi": ["Informatika", "Ilmu Komputer", "Sistem Informasi"],
        "Semester": [5, 5, 5],
        "Tugas": [100, 85, 75],
        "UTS": [100, 80, 70],
        "UAS": [100, 85, 80],
        "Grade": ["A", "B", "C"]
    })

# veryfing session for CRUD n log-in
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'edit_nim' not in st.session_state:
    st.session_state.edit_nim = None
if 'show_add_form' not in st.session_state:
    st.session_state.show_add_form = False

# log-in sidebar (it just looks cool like that :v)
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
        st.session_state.edit_nim = None 
        st.session_state.show_add_form = False 
        st.rerun()

st.title("🛠️ Admin Control Panel for Student Score System")
st.write("")
st.write("")
st.write("")

if st.session_state.logged_in:
    
    # CRUD (Create)
    if st.button("➕ Add New Student"):
        st.session_state.show_add_form = not st.session_state.show_add_form
        
    if st.session_state.show_add_form:
        with st.container(border=True):
            with st.form("add_form", clear_on_submit=True):
                col_id1, col_id2 = st.columns(2)
                nim = col_id1.text_input("NIM")
                name = col_id2.text_input("Full Name")
                
                col_ac1, col_ac2 = st.columns(2)
                prodi = col_ac1.text_input("Prodi")
                semester = col_ac2.number_input("Semester", min_value=1, max_value=14, value=5)
                
                st.write("---")
                st.write("**Input Scores**")
                c1, c2, c3 = st.columns(3)
                t = c1.number_input("Tugas", 0, 100, 0)
                u = c2.number_input("UTS", 0, 100, 0)
                a = c3.number_input("UAS", 0, 100, 0)
                
                if st.form_submit_button("Add Student"):
                    if name and nim:
                        if nim in st.session_state.df["NIM"].values:
                            st.error("Student with this NIM already exists!")
                        else:
                            avg = (t + u + a) / 3
                            new_student = pd.DataFrame({
                                "NIM": [nim], "Nama Lengkap": [name], "Prodi": [prodi], "Semester": [semester],
                                "Tugas": [t], "UTS": [u], "UAS": [a], "Grade": [calculate_grade(avg)]
                            })
                            st.session_state.df = pd.concat([st.session_state.df, new_student], ignore_index=True)
                            st.success("Student added!")
                            st.session_state.show_add_form = False
                            st.rerun()
                    else:
                        st.error("NIM and Name are required!")

    # CRUD (UPDATE)
    if st.session_state.edit_nim:
        student_data = st.session_state.df[st.session_state.df["NIM"] == st.session_state.edit_nim].iloc[0]
        st.write("---")
        st.info(f"**Editing Profile:** {student_data['Nama Lengkap']} ({student_data['NIM']})")
        
        with st.form("edit_form"):
            new_name = st.text_input("Full Name", value=student_data["Nama Lengkap"])
            ec1, ec2 = st.columns(2)
            new_prodi = ec1.text_input("Prodi", value=student_data["Prodi"])
            new_semester = ec2.number_input("Semester", min_value=1, max_value=14, value=int(student_data["Semester"]))
            
            st.write("**Edit Scores**")
            sc1, sc2, sc3 = st.columns(3)
            new_t = sc1.number_input("Tugas", 0, 100, int(student_data["Tugas"]))
            new_u = sc2.number_input("UTS", 0, 100, int(student_data["UTS"]))
            new_a = sc3.number_input("UAS", 0, 100, int(student_data["UAS"]))
            
            btn1, btn2 = st.columns([1, 8])
            if btn1.form_submit_button("Save", type="primary"):
                avg = (new_t + new_u + new_a) / 3
                idx = st.session_state.df[st.session_state.df["NIM"] == st.session_state.edit_nim].index[0]
                st.session_state.df.loc[idx, "Nama Lengkap"] = new_name
                st.session_state.df.loc[idx, "Prodi"] = new_prodi
                st.session_state.df.loc[idx, "Semester"] = new_semester
                st.session_state.df.loc[idx, "Tugas"] = new_t
                st.session_state.df.loc[idx, "UTS"] = new_u
                st.session_state.df.loc[idx, "UAS"] = new_a
                st.session_state.df.loc[idx, "Grade"] = calculate_grade(avg)
                st.session_state.edit_nim = None
                st.rerun()
                
            if btn2.form_submit_button("Cancel"):
                st.session_state.edit_nim = None
                st.rerun()

    # table view with edit n delete button
    st.write("### Student Table and Score")
    st.write("---")
    
    col_widths = [1.5, 2, 2, 1, 1, 1, 1, 1, 1, 1]
    headers = st.columns(col_widths)
    column_names = ["NIM", "Nama Lengkap", "Prodi", "Sem", "Tgs", "UTS", "UAS", "Grade", "Edit", "Delete"]
    
    for col, name in zip(headers, column_names):
        col.write(f"**{name}**")
        
    st.divider() 
    
    for index, row in st.session_state.df.iterrows():
        cols = st.columns(col_widths)
        cols[0].write(row['NIM'])
        cols[1].write(row['Nama Lengkap'])
        cols[2].write(row['Prodi'])
        cols[3].write(str(row['Semester']))
        cols[4].write(str(row['Tugas']))
        cols[5].write(str(row['UTS']))
        cols[6].write(str(row['UAS']))
        cols[7].write(f"**{row['Grade']}**")
        
        if cols[8].button("✏️", key=f"edit_{row['NIM']}"):
            st.session_state.edit_nim = row['NIM'] 
            st.rerun() 
            
        if cols[9].button("🗑️", type="primary", key=f"del_{row['NIM']}"):
            st.session_state.df = st.session_state.df[st.session_state.df["NIM"] != row['NIM']].reset_index(drop=True)
            st.rerun()

else:

    st.subheader("Student Grade Report")
    
    # toggle detailed scores logic
    show_full_scores = st.toggle("👁️ Show Detailed Scores (Tugas, UTS, UAS)")
    
    if show_full_scores:
        st.dataframe(st.session_state.df, use_container_width=True, hide_index=True)
    else:
        st.dataframe(st.session_state.df[["NIM", "Nama Lengkap", "Prodi", "Semester", "Grade"]], use_container_width=True, hide_index=True)
    
    st.info("💡 Log in as admin to manage student data.")