import os
import requests

OPENWEATHER_API_KEY = os.environ.get("OPENWEATHER_API_KEY", "")


# PAGASA Tropical Cyclone Wind Signal criteria (km/h sustained winds)
# Source: PAGASA official wind signal criteria
SIGNAL_CRITERIA = [
    {
        "signal": 1,
        "min_kmh": 30,
        "max_kmh": 60,
        "description": "Tropical Cyclone Wind Signal #1",
        "tagalog": "Signal Bilang 1",
        "impact": (
            "Maaaring maranasan ang malakas na hangin (30-60 km/h) sa loob ng 36 oras. "
            "Ligtas pa rin ang karamihan ng aktibidad. "
            "Bantayan ang mga balita mula sa PAGASA."
        ),
        "impact_en": (
            "Winds of 30-60 km/h expected within 36 hours. "
            "Most activities are still safe. "
            "Monitor PAGASA updates closely."
        ),
        "action": (
            "- Siguraduhing naka-charge ang inyong mga gadget\n"
            "- Ihanda ang emergency kit\n"
            "- Malaman ang pinakamalapit na evacuation center\n"
            "- Bantayan ang PAGASA at NDRRMC updates"
        ),
        "action_en": (
            "- Charge all devices\n"
            "- Prepare your emergency kit\n"
            "- Know your nearest evacuation center\n"
            "- Monitor PAGASA and NDRRMC updates"
        ),
    },
    {
        "signal": 2,
        "min_kmh": 61,
        "max_kmh": 120,
        "description": "Tropical Cyclone Wind Signal #2",
        "tagalog": "Signal Bilang 2",
        "impact": (
            "Malakas na hangin (61-120 km/h) inaasahan sa loob ng 24 oras. "
            "Posibleng magsimulang masira ang mga istruktura. "
            "Mapanganib para sa mga bangka at maliliit na sasakyan."
        ),
        "impact_en": (
            "Winds of 61-120 km/h expected within 24 hours. "
            "Light to moderate structural damage possible. "
            "Dangerous for small watercraft and vehicles."
        ),
        "action": (
            "- Ihanda ang go-bag at mahahalagang dokumento\n"
            "- Mag-stock ng pagkain at tubig para 3-5 araw\n"
            "- Kung nasa mababang lugar, mag-evacuate na\n"
            "- Huwag lumabas ng bahay kung hindi kailangan\n"
            "- I-secure ang mga bagay sa labas ng bahay"
        ),
        "action_en": (
            "- Prepare go-bag and important documents\n"
            "- Stock food and water for 3-5 days\n"
            "- If in low-lying areas, evacuate now\n"
            "- Stay indoors unless necessary\n"
            "- Secure all outdoor items"
        ),
    },
    {
        "signal": 3,
        "min_kmh": 121,
        "max_kmh": 170,
        "description": "Tropical Cyclone Wind Signal #3",
        "tagalog": "Signal Bilang 3",
        "impact": (
            "Napakalakas na hangin (121-170 km/h) inaasahan sa loob ng 18 oras. "
            "Malaking pinsala sa mga istruktura. "
            "Mapanganib ang baha at storm surge."
        ),
        "impact_en": (
            "Very strong winds of 121-170 km/h expected within 18 hours. "
            "Significant structural damage expected. "
            "Dangerous storm surge and flooding likely."
        ),
        "action": (
            "- MAG-EVACUATE NA AGAD kung nasa coastal o mababang lugar\n"
            "- Huwag maghintay pa — mapanganib na ang storm surge\n"
            "- Tumawag sa NDRRMC: 911 o Red Cross: 143\n"
            "- Huwag lumabas kahit kailan habang may bagyo\n"
            "- I-turn off ang main electrical switch"
        ),
        "action_en": (
            "- EVACUATE IMMEDIATELY if in coastal or low-lying areas\n"
            "- Do not wait — storm surge is life-threatening\n"
            "- Call NDRRMC: 911 or Red Cross: 143\n"
            "- Never go outside during the typhoon\n"
            "- Turn off main electrical switch"
        ),
    },
    {
        "signal": 4,
        "min_kmh": 171,
        "max_kmh": 220,
        "description": "Tropical Cyclone Wind Signal #4",
        "tagalog": "Signal Bilang 4",
        "impact": (
            "Matinding hangin (171-220 km/h) inaasahan sa loob ng 12 oras. "
            "Malawak na pinsala sa mga gusali at imprastraktura. "
            "Buhay-at-kamatayang sitwasyon."
        ),
        "impact_en": (
            "Extreme winds of 171-220 km/h expected within 12 hours. "
            "Widespread structural damage. "
            "Life-threatening situation."
        ),
        "action": (
            "- EMERGENCY: Mag-evacuate na ngayon — huwag nang mag-atubili\n"
            "- Kung hindi na makaalis, pumunta sa pinakamalakas na bahagi ng gusali\n"
            "- Tumawag sa 911 para sa tulong\n"
            "- Huwag lumabas kahit kailan"
        ),
        "action_en": (
            "- EMERGENCY: Evacuate immediately — do not hesitate\n"
            "- If unable to leave, go to the strongest part of the building\n"
            "- Call 911 for emergency assistance\n"
            "- Do not go outside under any circumstances"
        ),
    },
    {
        "signal": 5,
        "min_kmh": 221,
        "max_kmh": 9999,
        "description": "Tropical Cyclone Wind Signal #5",
        "tagalog": "Signal Bilang 5",
        "impact": (
            "Katastrophikong hangin (221+ km/h). "
            "Pinaka-mapanganib na antas. "
            "Katulad ng Bagyong Yolanda (Haiyan) — pinakamatinding bagyo."
        ),
        "impact_en": (
            "Catastrophic winds of 221+ km/h. "
            "Highest and most dangerous level. "
            "Similar to Typhoon Yolanda (Haiyan) — worst case scenario."
        ),
        "action": (
            "- PINAKAMATAAS NA ANTAS NG PANGANIB\n"
            "- Kung hindi pa nag-evacuate — pumunta sa pinakamalakas na istruktura\n"
            "- Manatili sa loob, malayo sa mga bintana\n"
            "- Handa sa posibleng storm surge na 5+ metro ang taas\n"
            "- Tumawag sa 911 agad"
        ),
        "action_en": (
            "- HIGHEST DANGER LEVEL\n"
            "- If not yet evacuated — go to the strongest structure available\n"
            "- Stay inside, away from windows\n"
            "- Prepare for possible storm surge over 5 meters\n"
            "- Call 911 immediately"
        ),
    },
]


def get_signal_number(wind_speed_kmh: float) -> dict | None:
    """Map wind speed in km/h to PAGASA Signal Number."""
    for signal in SIGNAL_CRITERIA:
        if signal["min_kmh"] <= wind_speed_kmh <= signal["max_kmh"]:
            return signal
    return None


def get_weather_and_signal(city: str) -> dict:
    """
    Fetch weather for a Philippine city and return:
    - current weather data
    - PAGASA signal number if wind speed qualifies
    - formatted context string for the agent
    """
    if not OPENWEATHER_API_KEY:
        return {
            "available": False,
            "context": "",
            "error": "No OpenWeatherMap API key configured.",
        }

    try:
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": f"{city},PH",
            "appid": OPENWEATHER_API_KEY,
            "units": "metric",
        }
        res = requests.get(url, params=params, timeout=5)
        res.raise_for_status()
        d = res.json()

        wind_mps = d["wind"]["speed"]  # meters per second
        wind_kmh = wind_mps * 3.6      # convert to km/h
        wind_kmh_rounded = round(wind_kmh, 1)

        signal = get_signal_number(wind_kmh)

        weather_desc = d["weather"][0]["description"].capitalize()
        temp = d["main"]["temp"]
        humidity = d["main"]["humidity"]
        city_name = d["name"]

        context_parts = [
            f"REAL-TIME WEATHER DATA for {city_name}, Philippines:",
            f"- Condition: {weather_desc}",
            f"- Temperature: {temp}°C",
            f"- Humidity: {humidity}%",
            f"- Wind speed: {wind_kmh_rounded} km/h ({wind_mps} m/s)",
        ]

        if signal:
            context_parts += [
                f"- PAGASA Wind Signal: {signal['description']} ({signal['tagalog']})",
                f"- Expected impact: {signal['impact_en']}",
                f"- Recommended actions:\n{signal['action_en']}",
            ]
        else:
            context_parts.append(
                "- Current wind speed does not reach Tropical Cyclone Wind Signal criteria."
            )

        return {
            "available": True,
            "city": city_name,
            "wind_kmh": wind_kmh_rounded,
            "signal": signal,
            "context": "\n".join(context_parts),
        }

    except requests.exceptions.HTTPError as e:
        if e.response.status_code == 404:
            return {
                "available": False,
                "context": "",
                "error": f"City '{city}' not found. Try using the provincial capital or a major city name.",
            }
        return {"available": False, "context": "", "error": str(e)}
    except Exception as e:
        return {"available": False, "context": "", "error": str(e)}
