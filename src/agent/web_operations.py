from dotenv import load_dotenv
import os
import requests
from urllib.parse import quote_plus

load_dotenv()

# def _make_api_request(url, **kwargs):
#     api_key = os.getenv("BRIGHTDATA_API_KEY")
#     headers = {
#         "Authorization": f"Bearer {api_key}",
#         "Content-Type": "application/json"
#     }
#     try:
#         response = requests.post(url, headers=headers, **kwargs)
#         response.raise_for_status()
#         return response.json()
    
#     except requests.exceptions.RequestException as e:
#         print(f"API request Failed: {e}")
#         return None
#     except Exception as e:
#         print(f"Unknown error: {e}")
#         return None

def _make_api_request(url, **kwargs):
    api_key = os.getenv("BRIGHTDATA_API_KEY")
    if not api_key:
        print("❌ ERROR: BRIGHTDATA_API_KEY not found in environment variables")
        print("Please check your .env file contains: BRIGHTDATA_API_KEY=your_key_here")
        return None
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    try:
        print(f"📡 Making request to: {url}")
        response = requests.post(url, headers=headers, **kwargs)
        print(f"📊 Response status: {response.status_code}")
        if response.status_code != 200:
            print(f"❌ Error response: {response.text}")
        response.raise_for_status()
        result = response.json()
        print(f"✅ API request successful")
        return result
        
    except requests.exceptions.RequestException as e:
        print(f"❌ API request failed: {e}")
        return None
    except Exception as e:
        print(f"❌ Unknown error: {e}")
        return None

def serp_search(query, engine = "google"):
    if engine == "google":
        base_url = "https://www.google.com/search"

    elif engine == "bing":
        base_url = "https://www.bing.com/search"
    
    elif engine == "duckduckgo":
        base_url = "https://duckduckgo.com/"
    
    elif engine == "brave":
        base_url = "https://search.brave.com/search"

    else:
        raise ValueError(f"Unknown engine {engine}")
    
    url = "https://api.brightdata.com/request"
    payload = {
        "zone": "ai_agent",
        "url": f"{base_url}?q={quote_plus(query)}&brd_json=1",
        "format":"raw"
    }

    full_response = _make_api_request(url, json=payload)
    if not full_response:
        return None
    
    extracted_data = {
        "knowledge": full_response.get("knowledge", {}),
        "organic": full_response.get("organic", []),
    }
    return extracted_data