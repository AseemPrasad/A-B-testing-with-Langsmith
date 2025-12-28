from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

def score_response(user_input, model_output):
    """
    Ask the LLM to score the response on clarity and helpfulness (1-5).
    Returns a dict: {'clarity': x, 'helpfulness': y}
    """
    judge_prompt = f"""
    Score the assistant's response from 1 to 5:

    User input:
    {user_input}

    Assistant response:
    {model_output}

    Return JSON only like this: {{"clarity": 4, "helpfulness": 5}}
    """

    response = client.chat.completions.create(
        model="mistralai/mistral-7b-instruct",
        max_tokens=60,
        messages=[{"role": "user", "content": judge_prompt}]
    )

    try:
        # Parse JSON from model
        import json
        return json.loads(response.choices[0].message.content)
    except:
        return {"clarity": None, "helpfulness": None}