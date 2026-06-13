import streamlit as st 

st.set_page_config(page_title="the intiligante calculater" , layout="centered")# set the page to be more pro

st.title("CALCULATER")
st.write("welcome! to my first internet website")

with st.sidebar : # transforme the list of operarions to the sidbar

    st.header("settings")
    st.write("---")
    st.info("advice! you can change the operation from here and the web will update aoutomaticlly ")

# enter the numbers in the main page
num_1 = st.number_input("enter the first  number :" , value=0.0)
num_2 = st.number_input("enter the second  number :" , value=0.0)

operation = st.selectbox("selet your operation :" , ["+","-","*","/","**(power)"])

if "my_history" not in st.session_state :
    st.session_state.my_history = [] 

if st.button("calcumate the result now") :

    result = None
    if operation == "+" :
        result = num_1 + num_2 

    elif operation == "-" :
        result = num_1 - num_2 

    elif operation == "*" :
        result = num_1 * num_2 

    elif operation == "/" :
        if num_2 == 0 :
            st.error("error! division by zero is not allowed")
        else : 
            result = num_1 / num_2

    elif operation == "**(power)" :
        result = num_1 ** num_2 

    if result is not None :
        st.success(f" the result is {result}")
        st.session_state.my_history.append(f"{num_1} {operation} {num_2} = {result}")

if st.session_state.my_history :
    st.write("---")
    st.subheader("my_history :")

    for item in reversed(st.session_state.my_history) : 
        st.text(item)
        