import google.generativeai as genai
API_KEY = "AIzaSyB-0WbBB4y2LNc0XAcIrAlnqz_oW9xag_Y"  # paste key directly here
genai.configure(api_key=API_KEY)
try:
    model = genai.GenerativeModel("gemini-2.0-flash")
    response = model.generate_content("Say hello!")
    print("✅ API Working! Response:", response.text)
except Exception as e:
    print("❌ Error:", e)