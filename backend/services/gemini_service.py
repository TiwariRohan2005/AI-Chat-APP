import google.generativeai as genai
from config import Config

# Configure API
genai.configure(api_key=Config.GEMINI_API_KEY)


def get_gemini_response(prompt):
    try:
        # ✅ Create model dynamically (new style)
        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash"
        )

        response = model.generate_content(prompt)

        return response.text if response.text else "No response"

    except Exception as e:
        print("Gemini Error:", e)
        return "⚠️ AI not responding"