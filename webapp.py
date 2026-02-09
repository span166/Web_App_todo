"""
# Use the below command in the terminal to run the web app. The directory should be the directory in which the code is.

streamlit run webapp.py

# Use the command below to create a requirement.txt file. This file contains all the packages that streamlit will
  need to host the code on a cloud server.

pip freeze > requirements.txt

"""
import streamlit as st                                # Streamlit package is used to create web app.
import backend_module as bm

st.title("Todo App")                                  # This creates the title of the page.
st.subheader("This is my todo app")                   # This creates the subheader.
st.write("This app is to increase your productivity")  # This writes the text on the web app.

todos = bm.get_todo()

def add_todo():                                       # This is a call back function calling the 'on_change' in input.
    new_todo=st.session_state["add"]                  # session state holds the value in key-value pair.
    todos.append(new_todo + '\n')
    bm.write_todo(todos)


for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)            # 'st.checkbox' Creates a selectable checkbox with input.
    if checkbox:
        todos.pop(index)
        bm.write_todo(todos)

        del st.session_state[todo]
        st.rerun()

st.text_input(label='Text Field below', placeholder="Enter a todo...",
              on_change=add_todo, key='add')


st.session_state