
import streamlit as st

from database import (
    create_table,
    add_task,
    get_tasks,
    complete_task,
    delete_task
)

# Page configuration
st.set_page_config(
    page_title="My To-Do List",
    page_icon="📝",
    layout="centered"
)

# Create database table
create_table()

# Application title
st.title("📝 My Daily To-Do List")
st.write("Manage your daily tasks easily!")

st.divider()

# Add new task
st.subheader("➕ Add New Task")

new_task = st.text_input(
    "Enter your task",
    placeholder="What do you need to do today?"
)

if st.button("Add Task", use_container_width=True):

    if new_task.strip():

        add_task(new_task.strip())

        st.success("Task added successfully!")

        st.rerun()

    else:
        st.warning("Please enter a task.")

st.divider()

# Get all tasks
tasks = get_tasks()

# Calculate task statistics
total_tasks = len(tasks)

completed_tasks = sum(
    1 for task in tasks if task[2] == 1
)

pending_tasks = total_tasks - completed_tasks

# Display dashboard
st.subheader("📊 Task Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Total Tasks", total_tasks)
col2.metric("Completed", completed_tasks)
col3.metric("Pending", pending_tasks)

st.divider()

# Display pending tasks
st.subheader("⏳ Pending Tasks")

pending = [task for task in tasks if task[2] == 0]

if pending:

    for task in pending:

        col1, col2, col3 = st.columns([5, 1, 1])

        col1.write(f"📌 {task[1]}")

        if col2.button("✓", key=f"complete_{task[0]}"):
            complete_task(task[0])
            st.rerun()

        if col3.button("🗑️", key=f"delete_{task[0]}"):
            delete_task(task[0])
            st.rerun()

else:
    st.info("No pending tasks!")

st.divider()

# Display completed tasks
st.subheader("✅ Completed Tasks")

completed = [task for task in tasks if task[2] == 1]

if completed:

    for task in completed:

        col1, col2 = st.columns([5, 1])

        col1.write(f"~~{task[1]}~~")

        if col2.button("🗑️", key=f"delete_completed_{task[0]}"):
            delete_task(task[0])
            st.rerun()

else:
    st.info("No completed tasks yet!")

st.divider()

st.caption("Made with Python and Streamlit ❤️")
