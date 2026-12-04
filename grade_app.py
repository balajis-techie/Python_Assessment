import math

import streamlit as st


def get_grade(mark: float) -> str:
    if not math.isfinite(mark) or not 0 <= mark <= 100:
        raise ValueError("Mark must be between 0 and 100.")
    if mark >= 90:
        return "A"
    if mark >= 80:
        return "B"
    if mark >= 70:
        return "C"
    if mark >= 60:
        return "D"
    return "E"


def format_mark(mark: float) -> str:
    return str(int(mark)) if mark.is_integer() else str(mark)


def main() -> None:
    st.title("Student Grade Manager")

    if "students" not in st.session_state:
        st.session_state.students = []

    with st.form("add_student_form", clear_on_submit=True):
        name = st.text_input("Student name")
        mark = st.number_input(
            "Mark (0-100)",
            min_value=0.0,
            max_value=100.0,
            value=0.0,
            step=0.1,
        )
        submitted = st.form_submit_button("Add student")

    if submitted:
        name = name.strip()
        if not name:
            st.error("Name cannot be blank.")
        elif name.isnumeric():
            st.error("Enter only Alpha values")
        else:
            st.session_state.students.append((name, mark))
            st.success(f"Added {name}.")

    students = st.session_state.students
    if not students:
        st.info("No students have been added yet.")
        return

    st.subheader("Student results")
    st.table(
        [
            {
                "Name": name,
                "Mark": format_mark(mark),
                "Grade": get_grade(mark),
            }
            for name, mark in students
        ]
    )

    marks = [mark for _, mark in students]
    average_mark = sum(marks) / len(marks)
    average_column, highest_column, lowest_column = st.columns(3)
    average_column.metric("Average", f"{average_mark:.1f}")
    highest_column.metric("Highest", format_mark(max(marks)))
    lowest_column.metric("Lowest", format_mark(min(marks)))


main()
