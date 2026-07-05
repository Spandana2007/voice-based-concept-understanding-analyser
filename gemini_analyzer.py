import google.generativeai as genai

def analyze_concept(topic, explanation, api_key):
    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("gemini-2.5-flash")
    prompt = f"""
    You are an AI teacher.

    Topic: {topic}

    Student Explanation:
    {explanation}

    Evaluate the student's understanding.

    Give:
    1. Score out of 10
    2. Strengths
    3. Weaknesses
    4. Suggestions for improvement
    """

    response = model.generate_content(prompt)

    return response.text