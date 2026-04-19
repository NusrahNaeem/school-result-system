import streamlit as st
from students import add_student, get_students, delete_student, update_student
from database import init_db
from utils import get_grade, get_status
from report import generate_report, generate_all_reports
from auth import login
import pandas as pd
import matplotlib.pyplot as plt
from attendance import (
    mark_attendance,
    get_attendance,
    get_attendance_percentage,
    get_monthly_attendance
)

# ---------------- INIT ----------------
init_db()

st.set_page_config(page_title="School System", layout="wide")
st.title("🏫 School Result Management System")

# ---------------- LOGIN ----------------
if "role" not in st.session_state:

    st.subheader("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    login_btn = st.button("Login")

    if login_btn:
        role = login(username, password)

        if role:
            st.session_state.role = role
            st.session_state.username = username
            st.success(f"Welcome {role}")
            st.rerun()   # 🔥 IMPORTANT FIX
        else:
            st.error("Invalid login")

    st.stop()

# ---------------- SIDEBAR ----------------
st.sidebar.success(f"Logged in as {st.session_state.username}")
st.sidebar.write(f"Role: {st.session_state.role}")

role = st.session_state.role


# 🔴 LOGOUT BUTTON
if st.sidebar.button("Logout"):
    st.session_state.clear()
    st.rerun()

# ---------------- ROLE-BASED MENU ----------------
if role in ["admin", "teacher"]:
    menu = st.sidebar.selectbox(
        "Menu",
        ["Dashboard", "Add Student", "View Students", "Student Profile", "Attendance"]
    )
else:
    menu = st.sidebar.selectbox("Menu", ["Student Profile"])

# ================= DASHBOARD =================
if menu == "Dashboard":
    st.subheader("📊 Analytics Dashboard")

    data = get_students()

    if data:
        df = pd.DataFrame(
            data,
            columns=["ID", "Name", "Math", "Science", "English", "Class"]
        )

        df["Total"] = df["Math"] + df["Science"] + df["English"]
        df["Average"] = df["Total"] / 3

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Students", len(df))
        col2.metric("Avg Score", round(df["Average"].mean(), 2))
        col3.metric("Highest", df["Average"].max())
        col4.metric("Lowest", df["Average"].min())

        st.divider()

        selected_class = st.selectbox(
            "Select Class",
            ["All"] + list(df["Class"].unique())
        )

        if selected_class != "All":
            df = df[df["Class"] == selected_class]

        st.subheader("🏆 Top 5 Students")
        st.dataframe(df.sort_values(by="Average", ascending=False).head(5))

        st.subheader("📊 Subject Performance")
        st.bar_chart(df[["Math", "Science", "English"]].mean())

        st.subheader("🥧 Grade Distribution")

        df["Grade"] = df["Average"].apply(get_grade)

        fig, ax = plt.subplots()
        ax.pie(df["Grade"].value_counts(), labels=df["Grade"].value_counts().index, autopct="%1.1f%%")
        st.pyplot(fig)

        st.dataframe(df)

    else:
        st.info("No data available")

# ================= ADD STUDENT =================
elif menu == "Add Student":

    if role not in ["admin", "teacher"]:
        st.warning("Access Denied")
        st.stop()

    st.subheader("➕ Add Student")

    name = st.text_input("Name")
    class_name = st.text_input("Class")

    math = st.number_input("Math", 0, 100)
    science = st.number_input("Science", 0, 100)
    english = st.number_input("English", 0, 100)

    if st.button("Add"):
        add_student(name, math, science, english, class_name)
        st.success("Student added!")

# ================= VIEW STUDENTS =================
elif menu == "View Students":

    st.subheader("📋 Manage Students")
    data = get_students()

    if data:
        df = pd.DataFrame(
            data,
            columns=["ID", "Name", "Math", "Science", "English", "Class"]
        )

        df["Total"] = df["Math"] + df["Science"] + df["English"]
        df["Average"] = df["Total"] / 3
        df["Grade"] = df["Average"].apply(get_grade)
        df["Status"] = df["Average"].apply(get_status)

        selected_class = st.selectbox("Filter Class", df["Class"].unique())
        df = df[df["Class"] == selected_class]

        st.dataframe(df)

        # ADMIN ONLY
        if role == "admin":
            st.divider()

            delete_id = st.number_input("Student ID", step=1)
            if st.button("Delete"):
                delete_student(delete_id)
                st.success("Deleted")

            edit_id = st.number_input("Edit ID", step=1)
            new_math = st.number_input("Math", 0, 100)
            new_science = st.number_input("Science", 0, 100)
            new_english = st.number_input("English", 0, 100)

            if st.button("Update"):
                update_student(edit_id, new_math, new_science, new_english)
                st.success("Updated")

        # REPORT
        st.divider()
        selected_name = st.selectbox("Select Student", df["Name"])
        student = df[df["Name"] == selected_name].iloc[0]

        if st.button("Generate Report"):
            file = generate_report(
                student["Name"],
                student["Math"],
                student["Science"],
                student["English"]
            )

            with open(file, "rb") as f:
                st.download_button("Download PDF", f, file_name=file)

        # ALL REPORTS
        if role == "admin":
            if st.button("Download All Reports"):
                zip_file = generate_all_reports(data)
                with open(zip_file, "rb") as f:
                    st.download_button("Download ZIP", f, file_name=zip_file)

    else:
        st.info("No data")

# ================= STUDENT PROFILE =================
elif menu == "Student Profile":

    st.subheader("👤 Student Profile")
    data = get_students()

    if data:
        df = pd.DataFrame(
            data,
            columns=["ID", "Name", "Math", "Science", "English", "Class"]
        )

        if role == "student":
            df = df[df["Name"] == st.session_state.username]

        student_name = st.selectbox("Select Student", df["Name"])
        student = df[df["Name"] == student_name].iloc[0]

        math = student["Math"]
        science = student["Science"]
        english = student["English"]

        total = math + science + english
        avg = total / 3

        st.write(f"Name: {student['Name']}")
        st.write(f"Class: {student['Class']}")
        st.write(f"Average: {round(avg,2)}")

        st.bar_chart({
            "Math": math,
            "Science": science,
            "English": english
        })

        # 📊 Attendance %
        attendance_pct = get_attendance_percentage(student["ID"])
        st.metric("Attendance %", f"{attendance_pct}%")

        # 📅 Monthly Attendance
        month = st.text_input("Month (YYYY-MM)", "2026-04")
        monthly_data = get_monthly_attendance(student["ID"], month)

        if monthly_data:
            st.dataframe(pd.DataFrame(monthly_data, columns=["Date", "Status"]))
        else:
            st.info("No records")

        if st.button("Generate Report"):
            file = generate_report(student["Name"], math, science, english)
            with open(file, "rb") as f:
                st.download_button("Download PDF", f, file_name=file)

    else:
        st.info("No data")

# ================= ATTENDANCE =================
elif menu == "Attendance":

    if role not in ["admin", "teacher"]:
        st.warning("Access Denied")
        st.stop()

    st.subheader("📅 Attendance System")

    data = get_students()

    if data:
        df = pd.DataFrame(
            data,
            columns=["ID", "Name", "Math", "Science", "English", "Class"]
        )

        student_name = st.selectbox("Select Student", df["Name"])
        student = df[df["Name"] == student_name].iloc[0]

        date = st.date_input("Date")
        status = st.selectbox("Status", ["Present", "Absent"])

        if st.button("Mark Attendance"):
            mark_attendance(student["ID"], str(date), status)
            st.success("Marked!")

        st.divider()

        records = get_attendance()
        if records:
            att_df = pd.DataFrame(records, columns=["ID", "Name", "Date", "Status"])
            st.dataframe(att_df)
        else:
            st.info("No attendance yet")

    else:
        st.info("No students found")