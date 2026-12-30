# ✈️ AI Travel Agent — Powered by LangGraph, Gemini & SerpApi 🌍

Welcome to the AI Travel Agent repository! This project uses **LangGraph**, **Google Gemini**, **SerpApi** (Google Flights & Google Hotels), and **SendGrid** inside a modern **Streamlit** interface to search live flights, recommend hotels, build day-by-day itineraries, and email finalized travel plans.

## Features

- **Live Flight & Hotel Search**: Fetches real-time round-trip flight options and hotel recommendations via SerpApi (`google_flights` and `google_hotels` engines).
- **Powered by Google Gemini**: Uses `langchain-google-genai` with tool calling to orchestrate searches and generate structured Markdown itineraries (with clean handling of Gemini's structured content blocks).
- **Stateful Interactions & Human-in-the-Loop**: Built with LangGraph so you can review the generated travel plan before choosing to send it via email.
- **Email Automation**: Sends formatted travel itineraries via SendGrid directly from the app's expandable email form.
- **Modern Streamlit UI**: Features a gradient hero header, card-based layout, loading spinners, clean Markdown rendering, and quick-fill sample prompt buttons in the sidebar.

## Tech Stack

- **Frontend**: Streamlit
- **Agent Framework**: LangGraph & LangChain
- **LLM**: Google Gemini (`langchain-google-genai`)
- **Search APIs**: SerpApi (`google_flights`, `google_hotels`)
- **Email**: SendGrid
- **Language**: Python 3.12

## Project Structure

```text
AI-Travel-Agent/
├── agents/
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── flights_finder.py
│   │   └── hotels_finder.py
│   ├── __init__.py
│   └── agent.py
├── images/
│   └── ai-travel.png
├── .env.example
├── .gitignore
├── app.py
├── LICENSE
├── README.md
└── requirements.txt
```

## Getting Started

1. **Clone the repository**
   ```bash
   git clone [https://github.com/badhon-datta/AI-Travel-Agent.git](https://github.com/badhon-datta/AI-Travel-Agent.git)
   cd AI-Travel-Agent
   ```

2. **Create and activate a virtual environment** (Python 3.12 recommended)
   ```bash
   python -m venv .venv
   # On Windows (CMD):
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Environment Variables

1. Copy the provided `.env.example` file to a new file named `.env` in the root directory:
   ```bash
   # On Windows (CMD):
   copy .env.example .env
   # On macOS/Linux:
   cp .env.example .env
   ```

2. Fill in your actual API keys in `.env`:
   ```env
   GOOGLE_API_KEY=your_gemini_api_key_here
   GEMINI_MODEL=gemini-3.8-flash
   SERPAPI_API_KEY=your_serpapi_api_key_here
   SENDGRID_API_KEY=your_sendgrid_api_key_here

   # Optional: LangSmith tracing (set to true only if you have a valid key)
   LANGCHAIN_TRACING_V2=false
   LANGSMITH_TRACING=false
   LANGCHAIN_API_KEY=your_langchain_api_key_here
   LANGCHAIN_PROJECT=ai_travel_agent
   ```

   > **Note:** Make sure `.env` is never committed to Git (it is already ignored in `.gitignore`). If you hit Gemini Free Tier daily quota limits (`429 RESOURCE_EXHAUSTED`), you can switch `GEMINI_MODEL` to another available model on your key or wait for the daily reset.

## How to Run the App

Start the Streamlit server:
```bash
streamlit run app.py
```

## Using the App

Enter your travel request with your **origin**, **destination**, **exact future dates (`YYYY-MM-DD`)**, and **number of travelers**—or click one of the **Quick Sample Prompts** in the sidebar.

**Example prompt:**
> Plan a 4-day, 3-night trip to Udaipur, Rajasthan for 2 adults and 0 children, departing from New Delhi (DEL) to Udaipur (UDR).
> - **Check-in date / Departure date:** 2027-01-15
> - **Check-out date / Return date:** 2027-01-18
> - **Currency:** USD
> - **Flight preference:** Round-trip economy class
> - **Hotel preference:** Mid-range hotels near Lake Pichola or Fateh Sagar Lake
> - **Output needed:** Available round-trip flight options, 3 hotel recommendations with nightly prices, and a day-by-day sightseeing itinerary.

> **Note:** Flight and hotel data is fetched live via SerpApi's Google Flights and Google Hotels engines. Always use **future dates** (`YYYY-MM-DD`) to avoid API `400 Bad Request` errors.

## Email Integration

After the itinerary is generated, open the **"Send this itinerary via email"** expander below the results card, enter the sender email, receiver email, and subject, and click **Send Email**.

## License

Distributed under the MIT License. See `LICENSE` for more information.
