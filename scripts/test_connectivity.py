import os
import asyncio
import sys
from dotenv import load_dotenv
from openai import AsyncOpenAI
import httpx

# Load environment variables
load_dotenv()

async def test_openai():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("[FAIL] OpenAI: OPENAI_API_KEY is not set in environment.")
        return False
    
    print("[INFO] Testing OpenAI connectivity...")
    try:
        client = AsyncOpenAI(api_key=api_key)
        # Use gpt-4o-mini as requested
        response = await client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": "Ping"}],
            max_tokens=5
        )
        message = response.choices[0].message.content.strip()
        print(f"[SUCCESS] OpenAI: Connected successfully. Response: '{message}'")
        return True
    except Exception as e:
        print(f"[FAIL] OpenAI: Connection failed with error: {e}")
        return False

async def test_elevenlabs():
    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        print("[FAIL] ElevenLabs: ELEVENLABS_API_KEY is not set in environment.")
        return False
    
    print("[INFO] Testing ElevenLabs connectivity...")
    try:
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
    openai_success = await test_openai()
    print("-" * 50)
    elevenlabs_success = await test_elevenlabs()
    print("=" * 50)
    
    if openai_success and elevenlabs_success:
        print("[SUCCESS] All connectivity tests passed successfully.")
        sys.exit(0)
    else:
        print("[FAIL] One or more connectivity tests failed. Check configurations.")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
