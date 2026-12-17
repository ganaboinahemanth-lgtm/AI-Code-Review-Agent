
import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()

with Hindsight(
    base_url=os.getenv("HINDSIGHT_BASE_URL"),
    api_key=os.getenv("HINDSIGHT_API_KEY")
) as client:

    # Save a coding preference
    client.retain(
        bank_id="code-review-agent",
        content="The developer prefers simple Python code with clear variable names and beginner-friendly explanations."
    )

    print("Memory saved successfully!")

    # Retrieve the saved preference
    results = client.recall(
        bank_id="code-review-agent",
        query="What coding style does the developer prefer?"
    )

    print("\nRetrieved memories:")

    for memory in results.results:
        print("-", memory.text)
