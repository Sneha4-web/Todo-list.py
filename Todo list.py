import streamlit as st
# Page configuration
st.set_page_config(
    page_title="TaskMate",
    page_icon="📝",
    layout="centered"
)
# Main heading
st.title("📝 To-Do List")
# Subheading
st.subheader("🤝 TaskMate")
st.write("Plan it. Do it. Complete it. 🚀")
# Initialize task list
if "tasks" not in st.session_state:
    st.session_state.tasks = []
# Add new task
st.subheader("➕ Add a New Task")
task = st.text_input("Enter your task:")
if st.button("Add Task"):
    if task.strip() != "":
        st.session_state.tasks.append({
            "task": task,
            "completed": False
        })
        st.success("Task added successfully! ✅")
    else:
        st.warning("Please enter a task.")
st.divider()
# Display tasks
st.subheader("📋 My Tasks")
if len(st.session_state.tasks) == 0:
    st.info("No tasks yet. Add your first task! 😊")
else:
    completed = 0
    for i, item in enumerate(st.session_state.tasks):
        col1, col2 = st.columns([5, 1])
        with col1:
            checked = st.checkbox(
                item["task"],
                value=item["completed"],
                key=f"task_{i}"
            )
            st.session_state.tasks[i]["completed"] = checked
            if checked:
                completed += 1
        with col2:
            if st.button("🗑️", key=f"delete_{i}"):
                st.session_state.tasks.pop(i)
                st.rerun()
    # Progress section
    total = len(st.session_state.tasks)
    if total > 0:
        progress = completed / total
        st.divider()
        st.subheader("📊 Progress")
        st.progress(progress)
        st.write(
            f"Completed: **{completed} / {total}** tasks"
        )
        if completed == total:
            st.success("🎉 Great job! All tasks are completed!")
