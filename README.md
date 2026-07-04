# AI Travel Planner for Students

A Streamlit web app that uses Google's Gemini API to generate personalized, budget-friendly travel itineraries for students — no maps API key required.

## Problem Statement

Planning trips is often time-consuming and expensive, especially for students with limited budgets. Current travel apps provide generic suggestions. This app integrates generative AI with a student's personal travel profile to create efficient, enjoyable, and affordable trip plans.

## Features

- **Travel Profile (Sidebar)** — Save destination, budget, dates, number of travelers, interests, travel style, and restrictions. Persists across the session.
- **Itinerary Planner (Tab 1)** — Generates a day-by-day itinerary with cost breakdown, transport options, food recommendations, money-saving tips, and a packing checklist. Downloadable as `.txt`.
- **Place Analysis (Tab 2)** — Upload a photo of a landmark or location; Gemini identifies it and returns entry fees, free alternatives, best budget visiting time, nearby cheap stays/food, and student discounts.
- **Travel Q&A (Tab 3)** — Ask any travel-related question (visas, transport passes, safety tips) and get advice tailored to your saved profile.

## Project Structure

```
AITravelPlanner/
├── AITravelPlanner.py     # Main Streamlit app
├── config.json            # Default settings and sample profile
├── requirements.txt       # Python dependencies
└── README.md               # This file
```

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Get a Gemini API key
Create a free key at [aistudio.google.com](https://aistudio.google.com).

### 3. Add your API key
Open `AITravelPlanner.py` and replace the placeholder:
```python
GOOGLE_API_KEY = "YOUR_GEMINI_API_KEY_HERE"
```

> **Security tip:** Don't commit a real API key to GitHub or share a file containing one. For production use, load it from an environment variable instead:
> ```python
> import os
> GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY")
> ```

### 4. Run the app
```bash
streamlit run AITravelPlanner.py
```
The app opens automatically at `http://localhost:8501`.

## Tech Stack

- **Frontend/App framework:** Streamlit
- **AI model:** Gemini 2.5 Flash (`google-generativeai`)
- **Image handling:** Pillow (PIL)

## How It Works

1. The student fills in their travel profile in the sidebar (destination, budget, dates, interests, etc.) and clicks **Update Profile**.
2. Each tab builds a prompt that combines the saved profile with the student's specific request (itinerary details, an uploaded photo, or a question).
3. The prompt is sent to Gemini via a shared `get_gemini_response()` function, which supports both text-only and text+image (multimodal) requests.
4. The response is rendered in the app with `st.markdown()`, and itineraries can be downloaded as a text file.

## Possible Extensions

- Add `st.map()` to visually plot destinations by parsing coordinates from Gemini's response.
- Add multi-day trip comparison (e.g., generate 2-3 itinerary options at different budget levels).
- Add expense tracking during the trip.
- Store multiple saved profiles for repeat trips.

## License

For educational/academic project use.
