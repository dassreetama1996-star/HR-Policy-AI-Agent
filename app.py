
import streamlit as st

from auth import authenticate
from hr_agent import ask_agent
from hr_tools import run_query


# Page configuration
st.set_page_config(
    page_title="HR Policy Agent",
    page_icon="🤖",
    layout="centered"
)


# Initialize session
if "user" not in st.session_state:
    st.session_state.user = None


# Login page
if st.session_state.user is None:

    st.title("🤖 HR Policy Agent")

    st.caption("AI-powered Employee Leave Assistant")

    st.subheader("User Login")

    with st.form("login_form", clear_on_submit=True):

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "Login",
            use_container_width=True
        )

    if submitted:

        try:

            user = authenticate(
                username.strip(),
                password
            )

            if user:

                st.session_state.user = user
                st.session_state.messages = []

                st.rerun()

            else:

                st.error("Invalid username or password.")

        except Exception:

            st.error(
                "Login service unavailable. Contact the administrator."
            )

    st.caption("Authorized personnel only.")

    st.stop()


# Retrieve logged-in user
current_user = st.session_state.user

employee_id = current_user["employee_id"]


# Verify active account and role
active_users = run_query(
    """
    SELECT role, manager_id
    FROM users
    WHERE employee_id = %s
    AND is_active = TRUE
    """,
    (employee_id,)
)


if not active_users:

    st.session_state.clear()

    st.rerun()


role = active_users[0]["role"]


# Clear conversation if role changes
if current_user["role"] != role:

    current_user["role"] = role

    st.session_state.messages = []


# Track authorized employee scope
authorized_users = run_query(
    """
    SELECT employee_id
    FROM users
    WHERE is_active = TRUE
    AND (
        employee_id = %s
        OR (%s = 'Manager' AND manager_id = %s)
        OR %s = 'HR'
    )
    ORDER BY employee_id
    """,
    (employee_id, role, employee_id, role)
)

access_scope = (
    role,
    tuple(user["employee_id"] for user in authorized_users)
)

if st.session_state.get("access_scope") != access_scope:

    st.session_state.messages = []

    st.session_state.access_scope = access_scope


# Sidebar
st.sidebar.header("User Profile")

st.sidebar.write(
    "Username:",
    current_user["username"]
)

st.sidebar.write(
    "Employee ID:",
    employee_id
)

st.sidebar.write(
    "Role:",
    role
)

st.sidebar.divider()

st.sidebar.write("Policy Version: 1.0 Draft")

st.sidebar.write("Powered by Groq AI")

st.sidebar.success("Authenticated Session")


# Logout button
if st.sidebar.button(
    "Logout",
    use_container_width=True
):

    st.session_state.clear()

    st.rerun()


# Initialize chat history
if "messages" not in st.session_state:

    st.session_state.messages = []


# Clear chat button
if st.sidebar.button(
    "Clear Chat",
    use_container_width=True
):

    st.session_state.messages = []

    st.rerun()


# Main application
st.title("🤖 HR Policy Agent")

st.caption("Confidential Employee Leave Assistant")

st.info(
    "This assistant provides advisory guidance "
    "based on the draft HR leave policy."
)


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# User question
question = st.chat_input(
    "Ask your HR question..."
)


if question:

    history = st.session_state.messages.copy()

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):

        st.markdown(question)


    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Processing your question..."):

            try:

                answer = ask_agent(
                    question=question,
                    current_user=current_user,
                    chat_history=history
                )

            except Exception:

                answer = (
                    "Unable to process your request. "
                    "Please contact the administrator."
                )

        st.markdown(answer)


    # Store response in session memory
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
