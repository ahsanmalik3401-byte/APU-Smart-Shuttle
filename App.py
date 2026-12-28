
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="APU Smart Shuttle",
    page_icon="🚌",
    layout="wide"
)

# Queue storage
if "queue" not in st.session_state:
    st.session_state.queue = []

if "counter" not in st.session_state:
    st.session_state.counter = 0

st.title("🚌 APU Smart Shuttle System")

st.write(
    "AI-Based Smart Shuttle Queue Management "
    "and Waiting Time Prediction System"
)

st.divider()

st.header("Student Dashboard")

name = st.text_input("Enter your name")

route = st.selectbox(
    "Select Shuttle Route",
    ["APU to LRT Station", "LRT Station to APU"]
)

if st.button("Join Shuttle Queue"):

    if not name.strip():
        st.warning("Please enter your name.")

    else:
        st.session_state.counter += 1

        queue_number = f"A{st.session_state.counter:03d}"

        student = {
            "Queue Number": queue_number,
            "Student Name": name.strip(),
            "Route": route,
            "Status": "Waiting"
        }

        st.session_state.queue.append(student)

        st.success("Successfully joined the shuttle queue!")

        st.info(f"Your Queue Number: {queue_number}")


# Queue information
st.divider()

st.header("📋 Current Shuttle Queue")

queue = st.session_state.queue

if queue:

    df = pd.DataFrame(queue)

    st.subheader("Queue Statistics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Students", len(queue))

    col2.metric("Waiting Students", len(queue))

    col3.metric(
        "Estimated Waiting Time",
        f"{len(queue) * 10} min"
    )

    st.subheader("Student Queue List")

    st.dataframe(df, use_container_width=True)

    st.subheader("Your Queue Details")

    selected_number = st.selectbox(
        "Select your Queue Number",
        [student["Queue Number"] for student in queue]
    )

    for index, student in enumerate(queue):

        if student["Queue Number"] == selected_number:

            st.success(
                f"Queue Number: {student['Queue Number']}"
            )

            st.info(
                f"Your Position: {index + 1}"
            )

            waiting_time = index * 10

            st.info(
                f"Estimated Waiting Time: {waiting_time} minutes"
            )

else:

    st.info("No students are currently in the shuttle queue.")

st.divider()

st.caption("APU Semester AI Project")
