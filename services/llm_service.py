import os
from groq import Groq
from dotenv import load_dotenv

from utils.cache import get_cache_key, get_from_cache, save_to_cache

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def call_llm(prompt):
    key = get_cache_key(prompt)
    cached = get_from_cache("llm", key)
    if cached:
        return cached

    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "You are a research analysis AI. Return ONLY valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
        )

        result = response.choices[0].message.content.strip()
        save_to_cache("llm", key, result)
        return result

    except Exception as e:
        print("LLM ERROR:", e)
        return """
        {
          "problem_statement": "Error occurred",
          "methodology": "N/A",
          "dataset_used": "N/A",
          "evaluation_metrics": "N/A",
          "accuracy": "0%",
          "limitations": "LLM failure"
        }
        """