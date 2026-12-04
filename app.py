import streamlit as st
import sqlite3

# --- DATABASE SETUP ---
def get_connection():
    # check_same_thread=False is needed because Streamlit runs across multiple threads
    return sqlite3.connect("todo.db", check_same_thread=False)

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                completed BOOLEAN NOT NULL DEFAULT 0
            )
        """)

# --- CRUD OPERATIONS ---
def add_task(title):
    with get_connection() as conn:
        conn.execute("INSERT INTO tasks (title, completed) VALUES (?, 0)", (title,))

def get_tasks():
    with get_connection() as conn:
        return conn.execute("SELECT id, title, completed FROM tasks").fetchall()

def toggle_task(task_id, current_status):
    with get_connection() as conn:
        conn.execute("UPDATE tasks SET completed = ? WHERE id = ?", (not current_status, task_id))

def delete_task(task_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))

def run_ui():
    # --- STREAMLIT UI ---
    init_db()
    st.set_page_config(page_title="Task Master", page_icon="✅")
    st.title("✅ Streamlit Task Manager")

    # 1. Input Form (Using st.form prevents the app from rerunning on every keystroke)
    with st.form("add_task_form", clear_on_submit=True):
        col1, col2 = st.columns([4, 1])
        new_task = col1.text_input("New Task", placeholder="Buy groceries...", label_visibility="collapsed")
        submitted = col2.form_submit_button("Add", use_container_width=True)

        if submitted and new_task.strip():
            add_task(new_task.strip())
            st.rerun()  # Force an immediate refresh to show the new task

    st.divider()

    # 2. Display Tasks
    tasks = get_tasks()

    if not tasks:
        st.info("No tasks yet! Add one above to get started.")
    else:
        for task_id, title, completed in tasks:
            col1, col2, col3 = st.columns([0.5, 4, 0.8])

            # Checkbox for completion status
            is_checked = col1.checkbox("", value=bool(completed), key=f"check_{task_id}")
            if is_checked != bool(completed):
                toggle_task(task_id, completed)
                st.rerun()

            # Strike-through text if completed
            if completed:
                col2.markdown(f"~~{title}~~")
            else:
                col2.write(title)

            # Delete button
            if col3.button("🗑️", key=f"del_{task_id}"):
                delete_task(task_id)
                st.rerun()

if '__name__' == '__main__':
    run_ui()
