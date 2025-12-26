import streamlit as st
import csv # to write user data to a file
import os # to check if the file exists
import bcrypt #password hashing

if 'logged_in' not in st.session_state:
    st.session_state['logged_in']= False
    st.session_state['user_name'] = ""
    st.session_state['user_email'] = ""

st.markdown("""
    <style>
    .stApp {
        background-color: #141414;
        color: white;
    }
    
    .stButton > button {
        background-color: #E50914;
        color: white;
        border: none;
        padding: 10px 20px;
        font-size: 16px;
    }
    
    label {
        color: white !important;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True) # Applies the custom CSS styling

st.title("Welcome to Netflix")
st.write("Sign up to start your membership ")
st.subheader("Enter your details below to sign up:")

page = st.radio("Choose an option:", ("Sign Up", "Log In")) #radio button to allow user to choose which page to go to
if page == "Sign Up":
    st.write("You are on the Sign Up page.")

    name = st.text_input("Name:")
    email = st.text_input("Email:")
    password = st.text_input("Password:", type="password")

    if st.button("Sign Up"): #trigger the sign up process
        if name and email and password:
            if "@" in email and "." in email:#checks if the email syntax is met
                if len(password) >=6 and len(password) <=15 : #checks if the password length meets requirements
                    
                    email_exists = False #flag to check if email already exists

                    if os.path.exists("users.csv"):
                        with open("users.csv", "r") as file:
                            reader = csv.reader(file)
                            next(reader) #skip header row
                            for row in reader:
                                if len(row) >=2 and row[1] == email: #checks that there are elements in the row. Safty check for empty rows
                                    email_exists = True
                                    break

                    if email_exists:
                        st.error("Email already registered. Please use a different email.") 
                    else:
                        
                        if not os.path.exists("users.csv"): #ensures file does not already exist on OS
                            with open("users.csv", "a") as file: #opens the csv "file"
                                writer = csv.writer(file) 
                                writer.writerow(["Name", "Email","Password"]) #creates a header row(title row) in csv file
                            
                        with open("users.csv", "a") as file:
                            writer = csv.writer(file)
                            hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())#hashes password before using writerow to input in csv
                            writer = writer.writerow([name, email, hashed_password.decode('utf-8')]) # takes name and email variable and appends input to the file

                        st.success("Sign up successful!")
                else:   
                    st.error("Password must be between 6 and 15 characters long.")
            else:
                st.error("Invalid email.")
        else:
            st.error("Please enter all the required details.")

elif page == "Log In":
    st.write("You are on the Log In page.")

    email = st.text_input("Email: ")
    password = st.text_input("Password: ", type="password")

    if st.button("Log In"):
        if email and password:
            login_successful = False #flag

            if os.path.exists("users.csv"):
                with open("users.csv") as file:
                    reader = csv.reader(file) #reads csv file 
                    next(reader) #skips over header 
                    for row in reader:
                        if len(row) >= 3 and row[1] == email:
                            if bcrypt.checkpw(password.encode('utf-8'), row[2].encode('utf-8')): #encodes the hashed password so it can be compared to plain text
                                login_successful = True
                                break

            if login_successful:
                st.session_state['logged_in'] = True
                st.session_state['user_name'] = row[0] #from csv
                st.session_state['user_email'] = row[1] #from csv
                st.success(f"Welcome back, {row[0]}!")
            else:
                st.error("Invalid email or password.")
        else:
            st.error("Please enter both email and password.")

st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: gray'>© 2025 Kalypso25 | Built with Streamlit</p>",
    unsafe_allow_html=True
)