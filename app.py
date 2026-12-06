
import streamlit as st
import pandas as pd

# Website settings
st.set_page_config(
    page_title="HR Analytics System",
    page_icon="👥",
    layout="wide"
)

# Employee dataset
data = {
    "Employee_ID": [101, 102, 103, 104, 105],
    "Name": ["Arun", "Priya", "Kumar", "Divya", "Rahul"],
    "Department": ["HR", "IT", "Sales", "Finance", "IT"],
    "Salary": [25000, 40000, 30000, 35000, 45000],
    "Experience": [2, 5, 3, 4, 7],
    "Performance": [4, 5, 3, 4, 5],
    "Left_Company": ["No", "No", "Yes", "No", "No"]
}

df = pd.DataFrame(data)

# Website heading
st.title("👥 HR Analytics Dashboard")
st.write("Employee Performance and Management System")

# Sidebar navigation
st.sidebar.title("HR Navigation")

page = st.sidebar.radio(
    "Select Page",
    [
        "Dashboard",
        "Employee Records",
        "Department Analysis",
        "Salary Analysis",
        "Performance Analysis",
        "Attrition Analysis"
    ]
)

# Dashboard page
if page == "Dashboard":

    st.header("Company Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Employees", len(df))
    col2.metric("Average Salary", f"₹{df['Salary'].mean():,.0f}")
    col3.metric("Departments", df["Department"].nunique())

    st.subheader("Employee Information")
    st.dataframe(df, use_container_width=True)

    st.subheader("Employees by Department")
    st.bar_chart(df["Department"].value_counts())

# Employee records page
elif page == "Employee Records":

    st.header("Employee Records")
    st.dataframe(df, use_container_width=True)

# Department analysis
elif page == "Department Analysis":

    st.header("Department Analysis")

    department_count = df["Department"].value_counts()

    st.bar_chart(department_count)

# Salary analysis
elif page == "Salary Analysis":

    st.header("Salary Analysis")

    department_salary = df.groupby(
        "Department"
    )["Salary"].mean()

    st.bar_chart(department_salary)

# Performance analysis
elif page == "Performance Analysis":

    st.header("Employee Performance")

    st.bar_chart(
        df.set_index("Name")["Performance"]
    )

# Attrition analysis
elif page == "Attrition Analysis":

    st.header("Employee Attrition Analysis")

    attrition_count = df["Left_Company"].value_counts()

    st.metric(
        "Employees Who Left",
        int((df["Left_Company"] == "Yes").sum())
    )

    st.bar_chart(attrition_count)

st.sidebar.success("HR Analytics System")
