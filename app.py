import streamlit as st
from expert_system import suggest_flight, suggest_cargo
from knowledge_base import flight_knowledge, cargo_knowledge
from datetime import datetime
import pandas as pd
import ast
import base64
import random

# Function to encode image to base64
def get_base64_image(path):
    with open(path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

bg_image = get_base64_image("airplane.jpeg")

st.set_page_config(page_title="AirJetX – Fly Smart", layout="wide")

# Custom styles
st.markdown(f"""
    <style>
    body {{
        background-image: url("data:image/jpeg;base64,{bg_image}");
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    .main {{ background-color: rgba(0, 0, 0, 0.85); padding: 10px; border-radius: 10px; }}
    h1, h2, h3 {{ font-family: 'Segoe UI', sans-serif; color: white; }}
    .navbar {{ display: flex; justify-content: center; gap: 12px; padding: 10px; background: linear-gradient(to right, #000, #333); border-radius: 8px; margin-bottom: 15px; }}
    .navbar button {{ background-color: white !important; color: #000 !important; font-weight: 600; border: 2px solid #fff; border-radius: 5px; padding: 0.5em 1em; transition: 0.3s ease; }}
    .navbar button:hover {{ background-color: #000 !important; color: white !important; }}
    .booking-box {{ background-color: #333; padding: 20px; border-radius: 10px; box-shadow: 0px 2px 10px rgba(0,0,0,0.5); margin-bottom: 20px; color: white; }}
    </style>
""", unsafe_allow_html=True)

# Session state init
for key, val in {
    'page': 'Home',
    'flight_recommended': None,
    'cargo_recommended': None,
    'booking_info': {},
    'booking_confirmed': False,
    'booking_history': []
}.items():
    if key not in st.session_state:
        st.session_state[key] = val

# Navigation functions
def reset_booking():
    st.session_state.flight_recommended = None
    st.session_state.cargo_recommended = None
    st.session_state.booking_info = {}
    st.session_state.booking_confirmed = False

def go_home(): st.session_state.page = 'Home'; reset_booking()
def go_book_flight(): st.session_state.page = 'Book Flight'; reset_booking()
def go_book_cargo(): st.session_state.page = 'Book Cargo'; reset_booking()
def go_info(): st.session_state.page = 'Info'; reset_booking()
def go_contact(): st.session_state.page = 'Contact'; reset_booking()
def go_feedback(): st.session_state.page = 'Feedback'; reset_booking()
def go_dashboard(): st.session_state.page = 'Dashboard'; reset_booking()

# Navigation bar
st.markdown('<div class="navbar">', unsafe_allow_html=True)
cols = st.columns(7)
btns = ["🏠 Home", "✈️ Flights", "📦 Cargo", "📊 Info", "📂 Dashboard", "☎️ Contact", "💬 Feedback"]
funcs = [go_home, go_book_flight, go_book_cargo, go_info, go_dashboard, go_contact, go_feedback]
for c, b, f in zip(cols, btns, funcs): c.button(b, on_click=f)
st.markdown('</div>', unsafe_allow_html=True)

# Header
st.markdown(f"<h1 style='text-align:center; color:#00bfff;'>🌟 Welcome to AirJetX</h1>", unsafe_allow_html=True)
st.markdown(f"<p style='text-align:center;'>📅 {datetime.today().strftime('%A, %d %B %Y')}</p>", unsafe_allow_html=True)

# Pages
if st.session_state.page == 'Home':
    st.markdown("""
    <div class="booking-box">
        <h3>🌐 Why Choose AirJetX?</h3>
        <ul>
            <li>🚀 Book domestic flights instantly</li>
            <li>📦 Reliable cargo scheduling</li>
            <li>📊 Flight & cargo expert insights</li>
            <li>☁️ Real-time weather check for departure city</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    city = st.text_input("Enter your city to check weather (simulation)")
    if city:
        temp = random.randint(18, 36)
        cond = random.choice(["Sunny", "Rainy", "Cloudy", "Clear"])
        st.info(f"Weather in {city}: {temp}°C, {cond}")

elif st.session_state.page == 'Book Flight':
    st.markdown("<div class='booking-box'><h3>✈️ Book a Flight</h3>", unsafe_allow_html=True)
    with st.form("flight_form"):
        source = st.text_input("From")
        destination = st.text_input("To")
        passengers = st.number_input("Passengers", min_value=1)
        travel_date = st.date_input("Date")
        travel_class = st.selectbox("Class", ["Economy", "Business", "First Class"])
        if st.form_submit_button("Search Flights"):
            if destination:
                st.session_state.flight_recommended = suggest_flight(source, destination, passengers, travel_class, travel_date)
            else:
                st.error("Please complete all fields.")
    if st.session_state.flight_recommended:
        st.success(f"✈️ Recommended Flight: {st.session_state.flight_recommended}")
        with st.form("flight_confirm"):
            name = st.text_input("Name")
            contact = st.text_input("Phone")
            email = st.text_input("Email")
            if st.form_submit_button("Confirm Booking"):
                info = {
                    'Type': 'Flight', 'Name': name, 'Contact': contact, 'Email': email,
                    'From': source, 'To': destination, 'Passengers': passengers,
                    'Class': travel_class, 'Date': str(travel_date),
                    'Flight': st.session_state.flight_recommended,
                    'Rating': None
                }
                st.session_state.booking_info = info
                st.session_state.booking_history.append(info)
                st.session_state.booking_confirmed = True

elif st.session_state.page == 'Book Cargo':
    st.markdown("<div class='booking-box'><h3>📦 Book Cargo</h3>", unsafe_allow_html=True)
    with st.form("cargo_form"):
        source = st.text_input("From", key="cs")
        destination = st.text_input("To", key="cd")
        weight = st.number_input("Weight (kg)", min_value=1, key="cw")
        cargo_type = st.selectbox("Cargo Type", ["Electronics", "Food", "Clothes", "Other"])
        travel_date = st.date_input("Date")
        if st.form_submit_button("Search Cargo"):
            if destination:
                st.session_state.cargo_recommended = suggest_cargo(source, destination, weight, cargo_type, travel_date)
            else:
                st.error("Please complete all fields.")
    if st.session_state.cargo_recommended:
        st.success(f"📦 Recommended Cargo Flight: {st.session_state.cargo_recommended}")
        with st.form("cargo_confirm"):
            name = st.text_input("Name", key="cn")
            contact = st.text_input("Phone", key="cp")
            email = st.text_input("Email", key="ce")
            if st.form_submit_button("Confirm Booking"):
                info = {
                    'Type': 'Cargo', 'Name': name, 'Contact': contact, 'Email': email,
                    'From': source, 'To': destination, 'Weight': weight,
                    'Cargo': cargo_type, 'Date': str(travel_date),
                    'Flight': st.session_state.cargo_recommended,
                    'Rating': None
                }
                st.session_state.booking_info = info
                st.session_state.booking_history.append(info)
                st.session_state.booking_confirmed = True

if st.session_state.booking_confirmed:
    st.balloons()
    st.markdown("### ✅ Booking Confirmed!")
    for k, v in st.session_state.booking_info.items():
        if k != 'Rating': st.write(f"**{k}:** {v}")
    with st.form("rate_form"):
        rating = st.slider("Rate your experience (1-5)", 1, 5)
        if st.form_submit_button("Submit Rating"):
            st.session_state.booking_info['Rating'] = rating
            st.success("Thanks for your rating!")

if st.session_state.page == 'Info':
    st.markdown("<div class='booking-box'><h3>📊 Info</h3>", unsafe_allow_html=True)

    def clean(x):
        return ", ".join(ast.literal_eval(x)) if isinstance(x, str) and x.startswith('[') else x

    st.subheader("✈️ Flights")
    df1 = pd.DataFrame(flight_knowledge)
    df1['class'] = df1['class'].apply(clean)
    df1['available_dates'] = df1['available_dates'].apply(clean)
    st.dataframe(df1)

    st.subheader("📦 Cargo")
    df2 = pd.DataFrame(cargo_knowledge)
    df2['cargo_types'] = df2['cargo_types'].apply(clean)
    df2['available_dates'] = df2['available_dates'].apply(clean)
    st.dataframe(df2)

    st.subheader("📈 Booking Stats")
    chart_df = pd.DataFrame({"Type": [b['Type'] for b in st.session_state.booking_history]})
    if not chart_df.empty:
        st.bar_chart(chart_df['Type'].value_counts())

elif st.session_state.page == 'Dashboard':
    st.markdown("<div class='booking-box'><h3>📂 My Bookings</h3>", unsafe_allow_html=True)
    for i, b in enumerate(st.session_state.booking_history[::-1], 1):
        st.write(f"### {i}. {b['Type']} Booking")
        for k, v in b.items():
            if k != 'Rating':
                st.write(f"**{k}:** {v}")
        if b['Rating']:
            st.write(f"⭐ Rating: {b['Rating']} / 5")
        if st.button(f"❌ Cancel {b['Type']} #{i}"):
            st.session_state.booking_history.remove(b)
            st.success(f"{b['Type']} Booking #{i} cancelled!")
            st.experimental_rerun()

elif st.session_state.page == 'Contact':
    st.markdown("""
    <div class='booking-box'>
        <h3>☎️ Contact Us</h3>
        <ul>
            <li><strong>Phone:</strong> +91-9876543210</li>
            <li><strong>Email:</strong> support@airjetx.com</li>
            <li><strong>Address:</strong> Mumbai, India</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

elif st.session_state.page == 'Feedback':
    st.markdown("<div class='booking-box'><h3>💬 Feedback</h3>", unsafe_allow_html=True)
    with st.form("feedback_form"):
        name = st.text_input("Your Name")
        message = st.text_area("Your Feedback")
        if st.form_submit_button("Submit"):
            st.success("✅ Thank you for your valuable feedback!")
