
import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

# =====================================
# CONFIGURATION
# =====================================

load_dotenv()
API_KEY = os.getenv("GROQ_API_KEY")

st.set_page_config(
    page_title="TravelGenie AI",
    page_icon="🌍",
    layout="wide"
)

if not API_KEY:
    st.error("API key not found. Please check your .env file.")
    st.stop()

client = Groq(api_key=API_KEY)

# =====================================
# SESSION STATE
# =====================================

if "history" not in st.session_state:
    st.session_state.history = []

# =====================================
# CUSTOM CSS - WHITE THEME
# =====================================

st.markdown("""
<style>

.stApp {
    background-color: #ffffff !important;
    color: #000000 !important;
}

header {
    background-color: #ffffff !important;
}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

h1, h2, h3, h4, p, label, span {
    color: #000000 !important;
}

.main-title {
    text-align: center;
    font-size: 46px;
    font-weight: 800;
    color: #000000 !important;
}

.subtitle {
    text-align: center;
    font-size: 17px;
    color: #444444 !important;
    margin-bottom: 25px;
}

[data-testid="stSidebar"] {
    background-color: #ffffff !important;
    border-right: 1px solid #dddddd;
}

[data-testid="stSidebar"] * {
    color: #000000 !important;
}

[data-testid="stChatInput"] {
    background-color: #ffffff !important;
    border: 2px solid #333333 !important;
    border-radius: 14px !important;
}

[data-testid="stChatInput"] textarea {
    background-color: #ffffff !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    caret-color: #000000 !important;
    font-size: 16px !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #666666 !important;
    -webkit-text-fill-color: #666666 !important;
}

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: #ffffff !important;
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
    caret-color: #000000 !important;
    border: 1px solid #999999 !important;
}

.stTextArea textarea::placeholder {
    color: #666666 !important;
    -webkit-text-fill-color: #666666 !important;
}

.stButton button {
    background-color: #ffffff !important;
    color: #000000 !important;
    border: 1px solid #333333 !important;
    border-radius: 10px !important;
    font-weight: bold !important;
    padding: 10px;
}

.stButton button:hover {
    background-color: #eeeeee !important;
}

[data-testid="stChatMessage"] {
    background-color: #ffffff !important;
    border: 1px solid #dddddd !important;
    border-radius: 12px !important;
    padding: 15px !important;
}

[data-testid="stChatMessage"] * {
    color: #000000 !important;
}

[data-testid="stCodeBlock"] {
    background-color: #f5f5f5 !important;
}

[data-testid="stCodeBlock"] code {
    color: #000000 !important;
}

[data-testid="stAlert"] * {
    color: #000000 !important;
}

.feature-card {
    background: #ffffff;
    border: 1px solid #dddddd;
    padding: 18px;
    border-radius: 12px;
    margin-bottom: 10px;
}

.footer {
    text-align: center;
    color: #333333;
    padding: 20px;
}

</style>
""", unsafe_allow_html=True)

# =====================================
# AI FUNCTION
# =====================================

def ask_ai(prompt, history=None):

    messages = [
        {
            "role": "system",
            "content": """
You are TravelGenie AI, an intelligent and professional
personal travel planning assistant.

Your responsibilities:

1. Create personalized travel itineraries.
2. Suggest destinations based on user preferences.
3. Estimate travel budgets.
4. Recommend accommodation options and food.
5. Create packing checklists.
6. Provide travel tips.
7. Help users plan memorable trips.

Response guidelines:

- Use simple and friendly English.
- Organize answers with headings.
- Use tables when useful.
- Give practical suggestions.
- Consider the user's budget and travel duration.
- Mention when prices are estimates.
- Never pretend that unverified hotel prices,
  bookings, opening hours or availability are live data.
- Remind users to verify important travel details.
"""
        }
    ]

    if history:
        messages.extend(history[-10:])

    messages.append({
        "role": "user",
        "content": prompt
    })

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        temperature=0.5
    )

    return response.choices[0].message.content


# =====================================
# HEADER
# =====================================

st.markdown(
    '<div class="main-title">🌍 TravelGenie AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Explore the World. Plan Your Journey. Travel Smarter.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# =====================================
# SIDEBAR
# =====================================

st.sidebar.title("🌍 TravelGenie")

st.sidebar.markdown("### Explore Features")

mode = st.sidebar.selectbox(
    "Choose your travel assistant",
    [
        "AI Travel Chat",
        "Smart Trip Planner",
        "Budget Planner",
        "Destination Finder",
        "Food Explorer",
        "Packing Assistant",
        "Travel Tips"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### ✨ About TravelGenie")

st.sidebar.write(
    "Your intelligent travel companion. "
    "Discover destinations, plan trips and "
    "explore the world with AI."
)

if st.sidebar.button("🗑️ Clear Chat History"):
    st.session_state.history = []
    st.rerun()

st.sidebar.divider()

st.sidebar.caption("Powered by Python + Streamlit + Groq AI")

# =====================================
# AI TRAVEL CHAT
# =====================================

if mode == "AI Travel Chat":

    st.subheader("💬 Chat with TravelGenie")

    st.write(
        "Ask anything about travelling, destinations, "
        "food, hotels or trip planning."
    )

    for message in st.session_state.history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_input = st.chat_input(
        "Where would you like to travel?"
    )

    if user_input:

        st.session_state.history.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.markdown(user_input)

        try:

            with st.chat_message("assistant"):

                with st.spinner("TravelGenie is thinking..."):

                    answer = ask_ai(
                        user_input,
                        st.session_state.history[:-1]
                    )

                st.markdown(answer)

            st.session_state.history.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as e:
            st.error(f"AI Error: {e}")

# =====================================
# SMART TRIP PLANNER
# =====================================

elif mode == "Smart Trip Planner":

    st.subheader("✈️ Create Your Dream Trip")

    st.write("Tell us your travel preferences.")

    with st.form("trip_form"):

        destination = st.text_input(
            "📍 Destination",
            placeholder="Example: Goa, Paris, Japan"
        )

        col1, col2 = st.columns(2)

        with col1:

            days = st.number_input(
                "🗓️ Number of days",
                min_value=1,
                max_value=60,
                value=5
            )

            budget = st.number_input(
                "💰 Total budget (₹)",
                min_value=1000,
                value=20000,
                step=1000
            )

        with col2:

            travelers = st.number_input(
                "👥 Number of travellers",
                min_value=1,
                max_value=50,
                value=2
            )

            travel_type = st.selectbox(
                "🎒 Travel style",
                [
                    "Adventure",
                    "Family",
                    "Luxury",
                    "Budget",
                    "Romantic",
                    "Solo",
                    "Cultural",
                    "Relaxation"
                ]
            )

        transport = st.selectbox(
            "🚆 Preferred transport",
            [
                "Any transport",
                "Flight",
                "Train",
                "Bus",
                "Car"
            ]
        )

        preferences = st.text_area(
            "Additional preferences",
            placeholder="Beaches, mountains, shopping, sightseeing..."
        )

        submit = st.form_submit_button(
            "🚀 Generate My Travel Plan"
        )

    if submit:

        if not destination.strip():

            st.warning("Please enter your destination.")

        else:

            prompt = f"""
Create a detailed travel itinerary.

Destination: {destination}
Duration: {days} days
Total budget: ₹{budget}
Travellers: {travelers}
Travel style: {travel_type}
Transport: {transport}
Preferences: {preferences}

Include:

1. Trip overview.
2. Day-by-day itinerary.
3. Places to visit.
4. Suggested activities.
5. Food recommendations.
6. Accommodation suggestions.
7. Estimated expense breakdown in INR.
8. Useful travel tips.

Keep the plan realistic and within the
given budget where possible.

Clearly identify estimated costs.
Do not claim live booking availability.
"""

            try:

                with st.spinner("Creating your dream itinerary..."):

                    answer = ask_ai(prompt)

                st.success("Your travel plan is ready!")

                st.markdown("## 🗺️ Your Travel Itinerary")

                st.markdown(answer)

            except Exception as e:
                st.error(f"Error: {e}")

# =====================================
# BUDGET PLANNER
# =====================================

elif mode == "Budget Planner":

    st.subheader("💰 Smart Travel Budget Planner")

    with st.form("budget_form"):

        destination = st.text_input(
            "Travel destination",
            placeholder="Example: Kerala"
        )

        budget = st.number_input(
            "Your total budget (₹)",
            min_value=1000,
            value=25000,
            step=1000
        )

        days = st.number_input(
            "Number of days",
            min_value=1,
            max_value=60,
            value=5
        )

        people = st.number_input(
            "Number of people",
            min_value=1,
            value=2
        )

        submit = st.form_submit_button(
            "Calculate Travel Budget"
        )

    if submit:

        if not destination.strip():
            st.warning("Enter your destination.")

        else:

            prompt = f"""
Create a detailed estimated travel budget.

Destination: {destination}
Budget: ₹{budget}
Duration: {days} days
People: {people}

Break down expenses into:

- Transportation
- Accommodation
- Food
- Sightseeing
- Shopping
- Emergency expenses

Provide a table, total estimate and
money-saving suggestions.

Use Indian Rupees.
Clearly state that costs are estimates.
"""

            try:

                with st.spinner("Calculating your budget..."):

                    answer = ask_ai(prompt)

                st.markdown("## Your Budget Report")
                st.markdown(answer)

            except Exception as e:
                st.error(f"Error: {e}")

# =====================================
# DESTINATION FINDER
# =====================================

elif mode == "Destination Finder":

    st.subheader("🌎 Discover Your Next Destination")

    preference = st.text_area(
        "What kind of destination are you looking for?",
        placeholder="Example: Beautiful beaches, mountains, peaceful places..."
    )

    budget = st.text_input(
        "Your approximate budget",
        placeholder="Example: ₹15,000"
    )

    country = st.text_input(
        "Preferred country or region",
        placeholder="Example: India or anywhere"
    )

    if st.button("🔍 Find Destinations"):

        if not preference.strip():

            st.warning("Please enter your preferences.")

        else:

            prompt = f"""
Suggest 5 travel destinations.

Preferences: {preference}
Budget: {budget}
Region: {country}

For each destination provide:

1. Destination name.
2. Why visit.
3. Main attractions.
4. Best season to visit.
5. Estimated budget.
6. Recommended duration.
"""

            try:

                with st.spinner("Finding destinations..."):

                    answer = ask_ai(prompt)

                st.markdown(answer)

            except Exception as e:
                st.error(f"Error: {e}")

# =====================================
# FOOD EXPLORER
# =====================================

elif mode == "Food Explorer":

    st.subheader("🍜 Explore Local Food")

    destination = st.text_input(
        "Enter your destination",
        placeholder="Example: Chennai, Italy, Japan"
    )

    food_type = st.selectbox(
        "Food preference",
        [
            "Vegetarian",
            "Non-Vegetarian",
            "Vegan",
            "Any food"
        ]
    )

    if st.button("🍽️ Explore Food"):

        if not destination.strip():

            st.warning("Enter a destination.")

        else:

            prompt = f"""
Recommend popular food experiences in {destination}.

Food preference: {food_type}

Include:

1. Famous local dishes.
2. Food descriptions.
3. Cultural food experiences.
4. Vegetarian options where relevant.
5. Approximate meal prices.
6. Food safety and allergy considerations.

Do not invent verified restaurant availability.
"""

            try:

                with st.spinner("Exploring local food..."):

                    answer = ask_ai(prompt)

                st.markdown(answer)

            except Exception as e:
                st.error(f"Error: {e}")

# =====================================
# PACKING ASSISTANT
# =====================================

elif mode == "Packing Assistant":

    st.subheader("🧳 Smart Packing Assistant")

    destination = st.text_input(
        "Where are you travelling?"
    )

    days = st.number_input(
        "Trip duration",
        min_value=1,
        max_value=60,
        value=5
    )

    season = st.selectbox(
        "Weather or season",
        [
            "Summer",
            "Winter",
            "Rainy",
            "Spring",
            "Not sure"
        ]
    )

    travel_type = st.selectbox(
        "Travel type",
        [
            "Adventure",
            "Family",
            "Business",
            "Solo",
            "Beach",
            "International"
        ]
    )

    if st.button("🧳 Create Packing List"):

        prompt = f"""
Create a useful packing checklist.

Destination: {destination}
Duration: {days} days
Season: {season}
Travel type: {travel_type}

Include:

1. Clothing.
2. Toiletries.
3. Electronics.
4. Travel documents.
5. Essential accessories.
6. Destination-specific items.

Organize the checklist clearly.
"""

        try:

            with st.spinner("Preparing your packing list..."):

                answer = ask_ai(prompt)

            st.markdown(answer)

        except Exception as e:
            st.error(f"Error: {e}")

# =====================================
# TRAVEL TIPS
# =====================================

elif mode == "Travel Tips":

    st.subheader("💡 Smart Travel Tips")

    destination = st.text_input(
        "Enter destination",
        placeholder="Example: Singapore"
    )

    if st.button("Get Travel Tips"):

        if not destination.strip():

            st.warning("Enter a destination.")

        else:

            prompt = f"""
Give useful travel advice for {destination}.

Include:

1. Safety tips.
2. Transportation.
3. Local customs.
4. Money-saving ideas.
5. Weather preparation.
6. Important travel documents.
7. Common tourist mistakes.

Keep the information practical and beginner-friendly.
Mention details that travellers should verify
with official sources.
"""

            try:

                with st.spinner("Preparing travel tips..."):

                    answer = ask_ai(prompt)

                st.markdown(answer)

            except Exception as e:
                st.error(f"Error: {e}")

# =====================================
# FOOTER
# =====================================

st.divider()

st.markdown("""
<div class="footer">
    <h3>🌍 TravelGenie AI</h3>
    Explore the World. Travel Smarter.
    <br><br>
    Powered by Python | Streamlit | Groq AI
    <br><br>
    Your Journey Begins Here ✈️
</div>
""", unsafe_allow_html=True)
