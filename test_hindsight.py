
import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()

client = Hindsight(
    base_url=os.getenv("HINDSIGHT_BASE_URL"),
    api_key=os.getenv("HINDSIGHT_API_KEY")
)

try:
    bank = client.create_bank(
        bank_id="code-review-agent",
        name="Code Review Agent",
        background="Remembers coding standards, common mistakes, and developer feedback."
    )

    print("Hindsight connected successfully!")
    print("Memory bank:", bank.bank_id)

except Exception as e:
    print("Connection error:", e)

finally:
    client.close()