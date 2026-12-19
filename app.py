"""CIS 211 Project #1: AI-assisted portfolio. Supplied navigation starter.
Run with: python -m streamlit run app.py
Keep the three navigation entries and the two function interfaces in planner.py.
"""
import streamlit as st
from planner import REFRESHMENT_PRICES, ROOM_FEES, calculate_event_cost, budget_balance

st.set_page_config(page_title="Learning Portfolio", layout="centered")


def home_page():
    st.title("Learning Portfolio")
    st.caption("Student demonstration. Use a fictional persona or a public alias.")
   
    st.subheader( "About Me" )
    st.write(
        "Hello! I am a dedicated computer science and information systems student"
        "focused on building clean.practical software solutions. Through my coursework"
        "in python programming, I have developed a strong foundation in data structures,"
        "modular design ,and automated testing. I enjoy translating  real- world business"
        "requirements into interactive web applications using tools like Streamlit."
        "My goal is to write readable ,reliable code while continuously improving "
        "problem-solvong and analytical skills."
    )
    st.subheader(Technical Skills)
    skills = [
            "Python Programming & Modular Functions",
            "Interactive  Web Apps with Streamlit",
            "Automated Unit Testing & Debugging ",
            "Data Structures (Lists & Dictionaries) ",
    ]
    for skill in skills:
        st.write(f"-{skill}")

        st.subheader("Student Profile")
        profile = {
            "Academic Focus" : "Computer Information Systems (CIS 211)",
            "Primary Language" : "Python 3",
            "Current Goal" : "Building interactive data and applications",
        }
        for label, value in profile.items ():
            st.write(f"**{label}:**{value}")
            
            
  st.info("Starter Home page: replace this message with your content.")


def coursework_page():
    st.title("Coursework Showcase")

    st.subheader("Lab 1: Input Validation and Conditional Logic")
    st.write(
        "This lab focused on building an interacive command line tool tto validate user entries"
        "and apply business rules dynamically. It reinforced core programming concepts including"
        "conditional statements, boolean expressions and numeric rounding.Through this exercise,"
        "I learned how to structure decision branches cleanly and verify edge cases before producing  final output."

    )

    st.subheader("Lab 2: Dictionariueus and Modular Functions ")
    st.write(
        "the purpose of this lab was to separate calculation logic from user output by organizing"
        "lookup tables into python dicctionaries. Key  concepts included defining reusable functions,"
        "passing arguements, and returning structured results without printing inside helper functions."
        "Completing this lab strenghtnened my ability to write testable code that integrates  smoothlywith automated test suites."
    )
    
    st.info("Starter Coursework page: add two accurate lab descriptions.")


def planner_page():
    st.title("Campus Event Budget Planner")
    st.caption("Fictional estimate only. No bookings, payments, or records are saved by this app.")

    st.subheader("Event Configuration")
    attendees = st.number_input("Number of Attendees", min_value=1, max_value=200,value=40, step=1)
    package  =  st.selectbox(" Refreshment Package" options= list(REFRESHMENT_PRICES()))
    room = st.selectbox("Event Room", options= list(ROOM_FEES.keys()))
    budget = st.number_input("Total Budget ($)", min_value= 0.00, max_value= 2000.00, value= 250.00, step= 10.00, format="%.2f")
    show_charft =  st.checkbox("Show Cost Breakdown Chart",value= True)
    
    costs= calculate_event_cost(attendees, package, room)
    remaining = budget_balance(budget, costs["total"])


st.subheader("Cost Estimate Summary")
col1, col2 = st.columns(2)
col1.metric("Subtotal", f"${costs['subtotal']:.2f}")
col1.metric("Discount (10% for 50+)", f"-${costs['discount']:.2f}")
col2.metric("Room Fee", f"${costs['room_fee']:.2f}")
col2.metric("Total Cost", f"${costs['total']:.2f}")

st.write(f"**Remaining Budget:** ${remaining:.2f}")
if remaining >= 0:
st.success(f"Status: Within budget (${remaining:.2f} remaining)")
else:
st.error(f"Status: Over budget (exceeded by ${abs(remaining):.2f})")


refreshments_after_discount = round(costs["subtotal"] - costs["discount"], 2)
breakdown = {
"Component": ["Refreshments (After Discount)", "Room Fee"],
"Amount ($)": [refreshments_after_discount, costs["room_fee"]],
}
    st.info("Starter Planner page: controls and calculations are not implemented yet.")



# Supplied navigation: these three callbacks are the app's three pages.
# You may change page content, but do not replace this with another framework.
nav = st.navigation([
    st.Page(home_page, title="Home", default=True),
    st.Page(coursework_page, title="Coursework", url_path="coursework"),
    st.Page(planner_page, title="Event Planner", url_path="planner"),
])
nav.run()
