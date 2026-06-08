import os
import asyncio
import sys
# pyrefly: ignore [missing-import]
from dotenv import load_dotenv
# pyrefly: ignore [missing-import]
from openai import AsyncOpenAI
# pyrefly: ignore [missing-import]
import httpx

# Load environment variables
load_dotenv()

async def test_groq():
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("[FAIL] Groq: GROQ_API_KEY is not set in environment.")
        return False
    
    print("[INFO] Testing Groq connectivity...")
    try:
        client = AsyncOpenAI(
            base_url="https://api.groq.com/openai/v1",
            api_key=api_key
        )
        # Use llama-3.1-8b-instant since llama3-8b-8192 is decommissioned
        response = await client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": "Ping"}],
            max_tokens=5
        )
        message = response.choices[0].message.content.strip()
        print(f"[SUCCESS] Groq: Connected successfully. Response: '{message}'")
        return True
    except Exception as e:
        print(f"[FAIL] Groq: Connection failed with error: {e}")
        return False

async def test_elevenlabs():
    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        print("[FAIL] ElevenLabs: ELEVENLABS_API_KEY is not set in environment.")
        return False
    
    print("[INFO] Testing ElevenLabs connectivity...")
    try:
        url = "https://api.api-key-verification.elevenlabs.io" # using their regular API for voices
        url = "https://api.elevenlabs.io/v1/voices"
        headers = {
            "xi-api-key": api_key,
            "accept": "application/json"
        }
        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=headers)
            if response.status_code == 200:
                voices = response.json().get("voices", [])
                print(f"[SUCCESS] ElevenLabs: Connected successfully. Retrieved {len(voices)} voices.")
                return True
            else:
                print(f"[FAIL] ElevenLabs: Request failed with status code {response.status_code}. Response: {response.text}")
                return False
    except Exception as e:
        print(f"[FAIL] ElevenLabs: Connection failed with error: {e}")
        return False

async def main():
    print("=== STARTING ENVIRONMENT CONNECTIVITY TESTS ===")
    groq_success = await test_groq()
    print("-" * 50)
    elevenlabs_success = await test_elevenlabs()
    print("=" * 50)
    
    if groq_success and elevenlabs_success:
        print("[SUCCESS] All connectivity tests passed successfully.")
        sys.exit(0)
    else:
        print("[FAIL] One or more connectivity tests failed. Check configurations.")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
