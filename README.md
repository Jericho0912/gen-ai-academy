# 🌀 Habagat — Typhoon Preparedness Assistant

AI agent built with Google ADK + Gemini that helps Filipino communities prepare for and recover from typhoons.

**Capabilities:**
- PAGASA Signal Number explainer with real-time wind data (OpenWeatherMap)
- Post-typhoon government assistance guide (DSWD, Malasakit, SSS, GSIS, PhilHealth)
- General preparedness advice in Filipino or English

**SDG 11** (Sustainable Communities) · **SDG 13** (Climate Action)

---

## File Structure

```
typhoon-agent/
├── app.py            # Flask server — routes and Web UI
├── agent.py          # ADK agent + intent routing logic
├── weather.py        # OpenWeatherMap + PAGASA Signal mapping
├── assistance.py     # Post-typhoon government assistance data
├── requirements.txt
├── Dockerfile
└── .env.example
```

---

## Run Locally

```bash
# 1. Create and activate virtual environment
python -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set environment variables
export GOOGLE_API_KEY=your_key_here
export OPENWEATHER_API_KEY=your_key_here  # optional but recommended

# 4. Run
python app.py
```

Open http://localhost:8080

---

## Get OpenWeatherMap API Key (Free)

1. Sign up at https://openweathermap.org/api
2. Go to API Keys tab and copy your key
3. Export it: `export OPENWEATHER_API_KEY=your_key`

The agent works without it — just no real-time wind/signal data.

---

## Deploy to Cloud Run

```bash
# 1. Set project
gcloud config set project YOUR_PROJECT_ID

# 2. Enable APIs
gcloud services enable run.googleapis.com cloudbuild.googleapis.com

# 3. Deploy
gcloud run deploy habagat \
  --source . \
  --region asia-southeast1 \
  --platform managed \
  --allow-unauthenticated \
  --set-env-vars GEMINI_MODEL=gemini-2.0-flash \
  --set-secrets GOOGLE_API_KEY=google-api-key:latest,OPENWEATHER_API_KEY=openweather-api-key:latest

# 4. Get your submission URL
gcloud run services describe habagat \
  --region asia-southeast1 \
  --format 'value(status.url)'
```

---

## Test with curl

```bash
curl http://localhost:8080/health

curl -X POST http://localhost:8080/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "anong signal ang nasa Cebu ngayon?", "city": "Cebu"}'

curl -X POST http://localhost:8080/ask \
  -H "Content-Type: application/json" \
  -d '{"question": "nawasak bahay ko, paano mag-apply sa DSWD?"}'
```

---

## Emergency Contacts

- NDRRMC: 911
- Philippine Red Cross: 143
- PAGASA: 1555
- DSWD: 8-951-2803
