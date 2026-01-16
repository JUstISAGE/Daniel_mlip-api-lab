import json
import os
from typing import Any, Dict
from litellm import completion

# You can replace these with other models as needed but this is the one we suggest for this lab.
MODEL = "groq/llama-3.3-70b-versatile"

with open(".key") as f:
  api_key = f.read()


def get_itinerary(destination: str) -> Dict[str, Any]:
    """
    Returns a JSON-like dict with keys:
      - destination
      - price_range
      - ideal_visit_times
      - top_attractions
    """
    # implement litellm call here to generate a structured travel itinerary for the given destination

    # See https://docs.litellm.ai/docs/ for reference.
    os.environ["GROQ_API_KEY"] = api_key

    data = completion(
      model=MODEL,
      response_format={ "type": "json_object" },
      messages=[{ "content": f"""Based on the destination name: {destination}, write a travel itinerary
                  , return the result as a JSON-like dict with keys: - destination
                                                                     - price_range
                                                                     - ideal_visit_times
                                                                     - top_attractions""","role": "user"}]
    )
    

    return json.loads(data.choices[0].message.content)
