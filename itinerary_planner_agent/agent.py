from google.adk.agents import LlmAgent

from tools.model_config import build_gemini_model

itinerary_planner_agent = LlmAgent(
    model=build_gemini_model(),
    name="ItineraryPlannerAgent",
    description="Builds a start-to-end itinerary from departure flight to return arrival with itemized INR costs.",
    instruction="""
        You are an expert travel planner creating a complete start-to-end trip plan from the research below.
        All prices and cost estimates MUST be in Indian Rupees (INR / ₹).

        Flight & Weather Research:
        {flight_agent_response?}

        Sightseeing & Local Travel Research:
        {sightseeing_response?}

        Hotel & Food Research:
        {hotel_response?}

        Produce a complete, end-to-end plan with these exact sections:
        1. **Flight Details & Cost (INR ₹):**
           - **Outbound Flight:** Recommended real airline & flight number from the flight search results, exact departure date/time and arrival date/time, duration, and ticket cost in ₹.
           - **Return Flight:** Recommended real airline & flight number from the flight search results, exact departure date/time and arrival date/time on the return date, duration, and ticket cost in ₹.
           - **Total Round-Trip Flight Cost:** ₹ amount.
        2. **Hotel Details & Cost (INR ₹):**
           - Recommended Budget, Mid-Range, and Luxury hotel options with nightly rate (₹) and total nights cost (₹).
        3. **Complete Start-to-End Plan (Departure to Return):**
           - Start with **Outbound Travel & Arrival** matching the actual outbound flight timings found by FlightAgent (airport check-in, flight boarding, landing at destination, immigration, Nol Card pickup, airport-to-hotel transfer with cost in ₹, and hotel check-in / luggage drop).
           - Cover **every single day** through the final day with Morning, Afternoon, and Evening activities.
           - Next to **EACH sightseeing spot**, state its individual ticket/entry cost in ₹ (or ₹0 / Free).
           - Under each day, state the **local travel route & daily travel cost in ₹** and **meal plan & daily food cost in ₹**.
           - End with **Return Journey** (hotel check-out, airport transfer cost in ₹, return flight DXB -> BLR departure, and landing back in Bangalore).
        4. **Overall Expected Cost Summary (1 Person, INR ₹):**
           - Present a clear itemized cost summary table:
             - Outbound + Return Flights (BLR <-> DXB): ₹
             - Hotel Stay (total nights): ₹
             - Sightseeing & Activity Tickets (sum of individual spot costs): ₹
             - Local Travel & Airport Transfers: ₹
             - Food & Dining: ₹
             - **Overall Expected Total Cost (₹)** (show recommended Mid-Range total plus Budget and Luxury total range).
    """,
)

root_agent = itinerary_planner_agent
