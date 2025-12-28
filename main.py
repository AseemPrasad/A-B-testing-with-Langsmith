import os
from dotenv import load_dotenv
from openai import OpenAI
from router import choose_prompt
from evaluate import score_response
from langsmith import Client as LangSmithClient

# Load environment variables
load_dotenv()

# Initialize OpenRouter client
client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# Initialize LangSmith client
ls_client = LangSmithClient(api_key=os.getenv("LANGCHAIN_API_KEY"))

# Function to load prompt from file
def load_prompt(filename):
    with open(f"prompts/{filename}", "r") as f:
        return f.read()

# User input
user_input = "Explain recursion in simple terms"

NUM_RUNS = 5  # Number of times to run the experiment

for i in range(NUM_RUNS):
    print(f"\n=== Run {i+1} ===")
    
    # Step 1: Choose a prompt version randomly
    version_file = choose_prompt()
    prompt_text = load_prompt(version_file)
    full_prompt = f"{prompt_text}\n\nUser question: {user_input}"

    print(f"\n--- Selected prompt: {version_file} ---")
    print(full_prompt)

    # Step 2: Call the cheap OpenRouter model
    response = client.chat.completions.create(
        model="mistralai/mistral-7b-instruct",
        max_tokens=120,  # safe for low credits
        messages=[
            {"role": "user", "content": full_prompt}
        ],
    )

    # Step 3: Print the model's response
    model_output = response.choices[0].message.content
    print(f"\n--- Model response ---")
    print(model_output)

    # Step 4: Score the model response
    scores = score_response(user_input, model_output)
    print(f"\n--- Scores ---")
    print(scores)

    # Step 5: Log run to LangSmith
    ls_client.create_run(
        run_type="prompt",  # FIXED: correct run_type
        name=f"Prompt A/B Test Run {i+1}",
        inputs={
            "user_input": user_input,
            "prompt_version": version_file,
            "prompt_text": full_prompt
        },
        outputs={
            "model_output": model_output,
            "scores": scores
        }
    )

print("\n✅ All runs logged to LangSmith!")