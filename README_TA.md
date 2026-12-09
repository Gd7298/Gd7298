# AI Photo Studio Android Project

இந்த ZIP ஒரு Kivy Android app source + Python backend starter.

## முக்கியமானவை
- APK உருவாக்க source code வழங்கப்பட்டுள்ளது; APK இன்னும் compile செய்யப்படவில்லை.
- AI generation-க்கு Comfy Cloud account, API key மற்றும் paid API access/credits தேவை. Unlimited free generation இல்லை.
- Comfy Cloud API key backend-ல் மட்டும் வைக்கவும்; APK-க்குள் வைக்க வேண்டாம்.
- உண்மையான நபர்களை அனுமதியின்றி நிர்வாணமாக்குதல்/sexual deepfake மற்றும் minors தொடர்பான படங்கள் ஆதரிக்கப்படாது.

## Backend
1. `backend/.env.example`-ஐ `.env` என copy செய்யவும்.
2. Comfy Cloud API key மற்றும் node IDs அமைக்கவும்.
3. Comfy-ல் test செய்யப்பட்ட API-format workflow-ஐ `backend/workflow_api.json` என வைக்கவும்.
4. `PROMPT_NODE_ID`, `IMAGE_NODE_ID`, `OUTPUT_NODE_ID`-ஐ workflow node IDs-க்கு மாற்றவும்.
5. Python 3.10+:
   `pip install -r requirements.txt`
   `uvicorn server:app --host 0.0.0.0 --port 8000`

## Android
1. `android_app/main.py`-ல் `API_BASE_URL`-ஐ உங்கள் HTTPS backend URL-ஆக மாற்றவும்.
2. Linux/WSL-ல் Buildozer install செய்து:
   `cd android_app`
   `buildozer android debug`
3. APK `android_app/bin/`-ல் உருவாகும்.

Comfy Cloud SDK வழிமுறை: https://docs.comfy.org/development/api-development/quickstart
