import streamlit as st
import os
import google.generativeai as genai
from PIL import Image

# ============================================================
#  Gemini
# ============================================================
GOOGLE_API_KEY = "insert your Google API key here"   
genai.configure(api_key=GOOGLE_API_KEY)

# ============================================================
# Initialize session state (student's travel profile)
# ============================================================
if 'travel_profile' not in st.session_state:
    st.session_state.travel_profile = {
        'destination': 'Goa, India',
        'budget': '₹8000 total for 3 days',
        'dates': '3 days, next weekend',
        'travelers': '2 students',
        'interests': 'Beaches\nLocal food\nNightlife\nHistory',
        'travel_style': 'Backpacking\nPublic transport\nHostel stays',
        'restrictions': 'No alcohol\nVegetarian food only'
    }

# ============================================================
# Function to get Gemini response (text and/or image)
# ============================================================
def get_gemini_response(input_prompt, image_data=None):
    model = genai.GenerativeModel('gemini-2.5-flash')

    content = [input_prompt]

    if image_data:
        content.extend(image_data)

    try:
        response = model.generate_content(content)
        return response.text
    except Exception as e:
        return f"Error generating response: {str(e)}"


def input_image_setup(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()
        image_parts = [{
            "mime_type": uploaded_file.type,
            "data": bytes_data
        }]
        return image_parts
    return None


# ============================================================
# App layout
# ============================================================
st.set_page_config(page_title="AI Travel Planner for Students", layout="wide")
st.header("🧳 AI Travel Planner for Students")
st.caption("Budget-friendly, personalized itineraries powered by Gemini")

# ============================================================
# Sidebar for travel profile
# ============================================================
with st.sidebar:
    st.subheader("Your Travel Profile")

    destination = st.text_area("Destination",
                                value=st.session_state.travel_profile['destination'])
    budget = st.text_area("Budget",
                           value=st.session_state.travel_profile['budget'])
    dates = st.text_area("Travel Dates / Duration",
                          value=st.session_state.travel_profile['dates'])
    travelers = st.text_area("Number of Travelers",
                              value=st.session_state.travel_profile['travelers'])
    interests = st.text_area("Interests",
                              value=st.session_state.travel_profile['interests'])
    travel_style = st.text_area("Travel Style",
                                 value=st.session_state.travel_profile['travel_style'])
    restrictions = st.text_area("Restrictions / Preferences",
                                 value=st.session_state.travel_profile['restrictions'])

    if st.button("Update Profile"):
        st.session_state.travel_profile = {
            'destination': destination,
            'budget': budget,
            'dates': dates,
            'travelers': travelers,
            'interests': interests,
            'travel_style': travel_style,
            'restrictions': restrictions
        }
        st.success("Profile updated!")

# ============================================================
# Main content area
# ============================================================
tab1, tab2, tab3 = st.tabs(["Itinerary Planner", "Place Analysis", "Travel Q&A"])

# ------------------------------------------------------------
# TAB 1: Itinerary Planner
# ------------------------------------------------------------
with tab1:
    st.subheader("Personalized Trip Itinerary")

    col1, col2 = st.columns(2)

    with col1:
        st.write("### Your Trip Requirements")
        user_input = st.text_area(
            "Describe any specific requirements for your trip:",
            placeholder="e.g., 'I want mostly free/low-cost activities and street food'"
        )

    with col2:
        st.write("### Your Travel Profile")
        st.json(st.session_state.travel_profile)

    if st.button("Generate Personalized Itinerary"):
        if not any(st.session_state.travel_profile.values()):
            st.warning("Please complete your travel profile in the sidebar first")
        else:
            with st.spinner("Planning your trip..."):
                # Construct the prompt
                prompt = f"""
                You are an expert budget travel planner specializing in student travel.
                Create a personalized day-by-day travel itinerary based on the following profile:

                Destination: {st.session_state.travel_profile['destination']}
                Budget: {st.session_state.travel_profile['budget']}
                Travel Dates/Duration: {st.session_state.travel_profile['dates']}
                Number of Travelers: {st.session_state.travel_profile['travelers']}
                Interests: {st.session_state.travel_profile['interests']}
                Travel Style: {st.session_state.travel_profile['travel_style']}
                Restrictions/Preferences: {st.session_state.travel_profile['restrictions']}

                Additional requirements: {user_input if user_input else "None provided"}

                Provide:
                1. A day-by-day itinerary with morning, afternoon, and evening plans
                2. Estimated cost breakdown for each day (transport, food, activities, stay)
                3. Budget-friendly local transport options between locations
                4. Cheap eats / local food recommendations that fit dietary restrictions
                5. Money-saving tips specific to this destination
                6. A packing checklist suited to the trip

                Format the output clearly with headings and bullet points.
                """

                response = get_gemini_response(prompt)

                st.subheader("Your Personalized Itinerary")
                st.markdown(response)

                # Add download button
                st.download_button(
                    label="Download Itinerary",
                    data=response,
                    file_name="travel_itinerary.txt",
                    mime="text/plain"
                )

# ------------------------------------------------------------
# TAB 2: Place Analysis (image upload, multimodal)
# ------------------------------------------------------------
with tab2:
    st.subheader("Place / Landmark Analysis")
    st.caption("Upload a photo of a place, landmark, or map screenshot to get budget travel info about it")

    uploaded_file = st.file_uploader("Upload an image of a place or landmark",
                                      type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_column_width=True)

        if st.button("Analyze Place"):
            with st.spinner("Analyzing location..."):
                image_data = input_image_setup(uploaded_file)

                prompt = f"""
                You are an expert budget travel guide for students.
                Identify the place/landmark in this image if recognizable.

                Consider the traveler's profile:
                Budget: {st.session_state.travel_profile['budget']}
                Travel Style: {st.session_state.travel_profile['travel_style']}
                Restrictions/Preferences: {st.session_state.travel_profile['restrictions']}

                Provide detailed information about:
                - Name and location of the place (best guess if uncertain)
                - Entry fees / costs (if any), and free alternatives nearby
                - Best budget-friendly time to visit (off-peak timing/season)
                - Nearby cheap food and stay options
                - Public transport options to reach it
                - Student discounts or ID-based concessions, if commonly available
                - Safety tips relevant to student/solo travelers

                If multiple landmarks or locations are visible, analyze each separately.
                """

                response = get_gemini_response(prompt, image_data)
                st.subheader("Place Analysis Results")
                st.markdown(response)

# ------------------------------------------------------------
# TAB 3: Travel Q&A
# ------------------------------------------------------------
with tab3:
    st.subheader("Travel Q&A")

    travel_query = st.text_input(
        "Ask any travel-related question",
        placeholder="e.g., 'How do I get a student rail discount in India?'"
    )

    if st.button("Get Travel Advice"):
        if not travel_query:
            st.warning("Please enter a travel question")
        else:
            with st.spinner("Researching your question..."):
                prompt = f"""
                You are an experienced budget travel consultant who specializes in
                advising students on affordable, safe, and efficient travel.
                Provide detailed, practical insights about:
                {travel_query}

                Consider the traveler's profile:
                {st.session_state.travel_profile}

                Include:
                1. A clear, direct answer
                2. Practical, actionable steps
                3. Any cost-saving tips relevant to students
                4. Safety or logistical precautions
                5. Useful apps, websites, or resources (general categories, not fake links)

                Use simple language but maintain accuracy.
                """

                response = get_gemini_response(prompt)
                st.subheader("Travel Advice")
                st.markdown(response)
