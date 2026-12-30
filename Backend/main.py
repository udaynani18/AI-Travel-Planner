
import os
from typing import Optional

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from langchain_groq import ChatGroq

# ----------------------------------------
# LOAD ENVIRONMENT VARIABLES
# ----------------------------------------

from pathlib import Path

load_dotenv(Path(__file__).resolve().parent / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL_NAME = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

# ----------------------------------------
# FASTAPI APPLICATION
# ----------------------------------------

app = FastAPI(
    title="AI Travel Planner API",
    description="AI-powered personalized and budget-aware travel planning application.",
    version="2.1.0",
)

# ----------------------------------------
# GROQ LLM CONFIGURATION
# ----------------------------------------

llm = None

if GROQ_API_KEY:
    llm = ChatGroq(
        model=MODEL_NAME,
        api_key=GROQ_API_KEY,
        temperature=0.2,
        max_retries=2,
        timeout=90,
    )

# ----------------------------------------
# REQUEST VALIDATION
# ----------------------------------------

class TripRequest(BaseModel):

    starting_loc: str = Field(
        ...,
        min_length=2,
        max_length=120
    )

    destination_loc: str = Field(
        ...,
        min_length=2,
        max_length=120
    )

    no_of_trip_dys: int = Field(
        ...,
        ge=1,
        le=30
    )

    no_of_people: int = Field(
        ...,
        ge=1,
        le=20
    )

    budget: float = Field(
        ...,
        gt=0,
        le=10_000_000,
        description="Total trip budget in INR"
    )

    specifications: Optional[str] = Field(
        default="",
        max_length=1500
    )


# ----------------------------------------
# ROOT ENDPOINT
# ----------------------------------------

@app.get("/")
def root():

    return {
        "message": "AI Travel Planner API is running successfully",
        "version": "2.1.0",
        "documentation": "/docs",
        "health": "/health"
    }


# ----------------------------------------
# HEALTH CHECK
# ----------------------------------------

@app.get("/health")
def health():

    return {
        "status": "running",
        "llm_configured": bool(llm),
        "model": MODEL_NAME
    }


# ----------------------------------------
# LLM CONNECTION TEST
# ----------------------------------------

@app.get("/test-llm")
def test_llm():

    if llm is None:
        raise HTTPException(
            status_code=503,
            detail="Groq API key is not configured."
        )

    try:

        response = llm.invoke(
            "Reply with exactly: Groq LLM connection successful."
        )

        return {
            "status": "success",
            "message": response.content,
            "model": MODEL_NAME
        }

    except Exception:

        raise HTTPException(
            status_code=502,
            detail="Unable to connect to the Groq LLM. Check API key, model access, quota and network."
        )


# ----------------------------------------
# BUILD TRAVEL PLANNING PROMPT
# ----------------------------------------

def build_prompt(trip: TripRequest) -> str:

    return f"""
You are an expert AI Travel Planning Assistant.

Your task is to create a realistic, personalized,
practical and budget-friendly travel plan.

==================================================
TRAVELLER INFORMATION
==================================================

Starting Location: {trip.starting_loc}

Destination: {trip.destination_loc}

Trip Duration: {trip.no_of_trip_dys} Days

Number of Travellers: {trip.no_of_people}

Total Group Budget: INR {trip.budget:,.2f}

Special Requirements:
{trip.specifications or "No special requirements provided."}

==================================================
TRAVEL PLANNING OBJECTIVES
==================================================

1. Understand the complete travel requirements.

2. Recommend suitable transportation from the
   starting location to the destination.

3. Compare different transportation options.

4. Estimate transportation costs for all travellers.

5. Recommend accommodation according to:
   - Total budget
   - Number of people
   - Number of nights
   - Location
   - User preferences

6. Create a day-by-day itinerary.

7. Recommend important tourist attractions.

8. Consider travel distances and realistic travel time.

9. Recommend suitable food options.

10. Consider the total group budget.

11. Calculate the complete trip expenses.

12. Compare estimated expenses with the given budget.

13. If the trip exceeds the budget:
    - Identify expensive components.
    - Suggest cheaper alternatives.
    - Reduce unnecessary expenses.
    - Provide a revised budget.

14. Avoid unrealistic schedules.

15. Include sufficient rest and meal breaks.

==================================================
COST CALCULATION RULES
==================================================

1. Treat the supplied budget as the total budget
   for the entire group.

2. Clearly distinguish per-person and group costs.

3. Do not multiply group costs by the number of people again.

4. Calculate:

   Transportation Cost
   Accommodation Cost
   Food Cost
   Local Transportation Cost
   Activities Cost
   Miscellaneous Cost
   Contingency

5. Calculate:

   Total Estimated Cost =
   Transportation +
   Accommodation +
   Food +
   Local Transportation +
   Activities +
   Miscellaneous +
   Contingency

6. Remaining Budget =
   User Budget - Total Estimated Cost

7. If the remaining budget is positive,
   classify the trip as WITHIN BUDGET.

8. If the remaining budget is negative,
   classify the trip as OVER BUDGET.

9. Never claim exact current prices without
   a verified live data source.

10. Clearly label all costs as estimates.

==================================================
RESPONSE FORMAT
==================================================

# 1. TRIP OVERVIEW

Provide:
- Starting Location
- Destination
- Trip Duration
- Number of Travellers
- Total Budget
- Travel Style
- Special Requirements

# 2. TRANSPORTATION PLAN

Provide:
- Recommended transportation
- Travel duration
- Estimated group cost
- Alternative transportation
- Advantages and disadvantages

# 3. ACCOMMODATION PLAN

Provide:
- Recommended accommodation type
- Recommended area
- Number of nights
- Estimated cost per night
- Total estimated accommodation cost

# 4. DAY-BY-DAY ITINERARY

For every day include:

Morning:
- Places to visit
- Activities

Afternoon:
- Places to visit
- Activities

Evening:
- Places to visit
- Activities

Also include:
- Estimated travel time
- Food estimate
- Activity estimate
- Daily estimated cost

# 5. FOOD PLAN

Provide:
- Breakfast
- Lunch
- Dinner
- Snacks
- Daily food cost
- Total group food cost

# 6. COMPLETE BUDGET BREAKDOWN

Provide:
- Transportation
- Accommodation
- Food
- Local Transportation
- Activities
- Miscellaneous
- Contingency

# 7. BUDGET ANALYSIS

Provide:
- Total Estimated Cost
- User Budget
- Remaining Budget OR Amount Over Budget
- Budget Status

# 8. BUDGET OPTIMIZATION

Suggest ways to reduce expenses.

Provide a revised estimated cost if over budget.

# 9. IMPORTANT TRAVEL TIPS

Include:
- Safety
- Local transportation
- Things to carry
- Weather verification
- Local customs
- Booking advice

# 10. FINAL RECOMMENDATION

Explain:
- Whether the trip is practical.
- Whether it fits the budget.
- Best transport option.
- Accommodation recommendation.
- Important attractions.
- Assumptions and limitations.

==================================================
IMPORTANT RULES
==================================================

- Never invent live hotel availability.
- Never invent flight or train schedules.
- Never claim bookings are confirmed.
- Never fabricate live prices.
- Mention that estimates must be verified before booking.
- Consider the number of people.
- Respect the user's budget.
- Prioritize the user's special requirements.
- Use clear headings and readable tables.
- Make the itinerary realistic and practical.

Now generate the complete personalized travel plan.
"""


# ----------------------------------------
# TRAVEL PLANNING API
# ----------------------------------------

@app.post("/plan_trip")
def plan_the_trip(trip: TripRequest):

    # Check LLM configuration

    if llm is None:

        raise HTTPException(
            status_code=503,
            detail="Groq API is not configured. Check your backend .env file."
        )

    # Clean input values

    trip.starting_loc = trip.starting_loc.strip()

    trip.destination_loc = trip.destination_loc.strip()

    if not trip.starting_loc or not trip.destination_loc:

        raise HTTPException(
            status_code=422,
            detail="Starting location and destination are required."
        )

    try:

        # Build prompt

        prompt = build_prompt(trip)

        # Invoke Groq LLM

        response = llm.invoke(prompt)

        # Extract generated content

        content = response.content

        if not isinstance(content, str):

            content = "\n".join(
                part.get("text", "") if isinstance(part, dict)
                else str(part)
                for part in content
            )

        if not content.strip():

            raise HTTPException(
                status_code=502,
                detail="The AI returned an empty travel plan. Please try again."
            )

        # Return API response

        return {
            "status": "success",
            "message": "Travel plan generated successfully",
            "content": content,
            "model": MODEL_NAME,
            "trip_details": {
                "starting_location": trip.starting_loc,
                "destination": trip.destination_loc,
                "days": trip.no_of_trip_dys,
                "people": trip.no_of_people,
                "budget": trip.budget
            },
            "note": "All prices are indicative estimates and have not been verified live."
        }

    except HTTPException:
        raise

    except Exception:

        raise HTTPException(
            status_code=502,
            detail="AI service failed. Check Groq API key, model access, quota and internet connection."
        )
