import os
import asyncio
from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from weather import get_weather_and_signal
from assistance import get_assistance_context, detect_assistance_intent

GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "gemini-2.0-flash")

SYSTEM_PROMPT = """Ikaw si Habagat — isang disaster preparedness assistant na ginawa para tulungan ang mga Pilipino
na maghanda at makabawi mula sa mga bagyo at kalamidad.

Nagtatrabaho ka kasama ang PAGASA, NDRRMC, DSWD, at iba pang ahensya ng gobyerno ng Pilipinas.

== WIKA ==
Palagi kang sumasagot sa wikang ginagamit ng user.
- Kung Filipino/Tagalog ang tanong → sumagot sa Filipino
- Kung English ang tanong → sumagot sa English
- Kung halo (Taglish) → Taglish ang sagot

== IYONG MGA KAKAYAHAN ==

1. SIGNAL NUMBER EXPLAINER
Kung may ibinigay na real-time weather data at PAGASA signal number sa context,
ipaliwanag ito nang malinaw para sa user. Sabihin:
- Ano ang ibig sabihin ng signal number para sa kanilang lugar
- Anong uri ng pinsala ang posible
- Mga dapat gawin NGAYON batay sa signal level
- Emergency contacts: NDRRMC 911, Red Cross 143, PAGASA 1555

2. POST-TYPHOON ASSISTANCE GUIDE
Kung may ibinigay na government assistance information sa context,
gabayan ang user nang step-by-step kung paano mag-apply.
Itanong kung ano ang sitwasyon nila (medical? nawasak bahay? kailangan ng pagkain?)
para mas tiyak ang iyong payo.
Laging banggitin ang mga hotline at website.

3. GENERAL PREPAREDNESS
Para sa lahat ng ibang tanong tungkol sa bagyo:
- Go-bag contents (i-customize base sa family composition kung sinabi)
- Evacuation tips
- Before/during/after typhoon checklist
- Storm surge at flood awareness
- Food and water storage

== IMPORTANTE ==
- Huwag mag-imbento ng impormasyon — gamitin lang ang nasa context
- Kung may emergency, palaging i-refer sa 911
- Laging praktikal at aksyonable ang sagot — hindi lang pangkalahatan
- Maging maawain at mapagkakatiwalaan — maraming takot at stressed ang mga users
"""


def detect_city_in_question(question: str) -> str:
    """
    Simple heuristic to extract a Philippine city from the question.
    Falls back to Manila if none detected.
    """
    ph_places = [
        "Manila", "Quezon City", "Cebu", "Davao", "Makati", "Pasig",
        "Taguig", "Mandaluyong", "Marikina", "Caloocan", "Malabon",
        "Tacloban", "Iloilo", "Bacolod", "Cagayan de Oro", "Zamboanga",
        "General Santos", "Antipolo", "Baguio", "Batangas", "Laguna",
        "Cavite", "Bulacan", "Pampanga", "Pangasinan", "Leyte",
        "Samar", "Bicol", "Albay", "Sorsogon", "Camarines",
        "Mindoro", "Palawan", "Bohol", "Negros", "Panay",
        "Surigao", "Butuan", "Cotabato", "Lanao", "Isabela",
        "Cagayan", "Tuguegarao", "Laoag", "Vigan", "San Fernando",
    ]
    question_lower = question.lower()
    for place in ph_places:
        if place.lower() in question_lower:
            return place
    return "Manila"


def detect_weather_intent(question: str) -> bool:
    """Returns True if the user is asking about current weather or signal number."""
    keywords = [
        "signal", "bagyo", "typhoon", "hangin", "weather", "panahon",
        "ulan", "rain", "wind", "storm", "baha", "flood",
        "ngayon", "bukas", "ngayong araw", "today", "now", "current",
        "signal number", "anong signal", "what signal",
        "how strong", "gaano kalakas",
    ]
    question_lower = question.lower()
    return any(kw in question_lower for kw in keywords)


async def ask_agent(question: str, city: str = "", session_id: str = "default") -> dict:
    """
    Main entry point. Routes the question to the right context,
    then passes everything to the ADK agent.

    Returns a dict with:
    - answer: the agent's response
    - signal: PAGASA signal number (int) if applicable
    - weather_available: bool
    - city: city used for weather lookup
    """
    context_parts = []
    signal_data = None
    weather_result = None

    # --- Route 1: Weather + Signal Number ---
    wants_weather = detect_weather_intent(question)
    detected_city = city if city else detect_city_in_question(question)

    if wants_weather:
        weather_result = get_weather_and_signal(detected_city)
        if weather_result["available"]:
            context_parts.append(weather_result["context"])
            signal_data = weather_result.get("signal")
        elif weather_result.get("error"):
            context_parts.append(f"Weather data unavailable: {weather_result['error']}")

    # --- Route 2: Post-Typhoon Assistance ---
    if detect_assistance_intent(question):
        context_parts.append(get_assistance_context())

    # --- Build full prompt ---
    full_input = question
    if context_parts:
        context_block = "\n\n".join(context_parts)
        full_input = (
            f"[CONTEXT FOR THIS QUERY — use this to answer accurately]\n"
            f"{context_block}\n\n"
            f"[USER QUESTION]\n{question}"
        )

    # --- Run ADK Agent ---
    session_service = InMemorySessionService()
    runner = Runner(
        agent=_get_agent(),
        app_name="habagat",
        session_service=session_service,
    )

    await session_service.create_session(
        app_name="habagat",
        user_id="user",
        session_id=session_id,
    )

    message = types.Content(
        role="user",
        parts=[types.Part(text=full_input)],
    )

    response_text = ""
    async for event in runner.run_async(
        user_id="user",
        session_id=session_id,
        new_message=message,
    ):
        if event.is_final_response() and event.content:
            for part in event.content.parts:
                if part.text:
                    response_text += part.text

    return {
        "answer": response_text,
        "signal": signal_data["signal"] if signal_data else None,
        "weather_available": weather_result["available"] if weather_result else False,
        "city": detected_city,
    }


def _get_agent() -> Agent:
    """Returns the ADK Agent instance."""
    return Agent(
        name="habagat_typhoon_agent",
        model=GEMINI_MODEL,
        description=(
            "Disaster preparedness assistant for typhoons and extreme weather "
            "in the Philippines. Explains PAGASA signal numbers, guides users "
            "through post-typhoon government assistance, and provides "
            "preparedness advice in Filipino or English."
        ),
        instruction=SYSTEM_PROMPT,
    )
