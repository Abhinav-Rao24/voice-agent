import os
import asyncio
import sys
from dotenv import load_dotenv
from openai import AsyncOpenAI

# Load environment variables
load_dotenv()

async def test_groq_whisper(audio_file_path: str):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("[FAIL] Groq: GROQ_API_KEY is not set in environment.")
        return False
    
    if not os.path.exists(audio_file_path):
        print(f"[FAIL] Audio file not found at: {audio_file_path}")
        print("Please place a small .wav or .mp3 file in the project folder and update the path.")
        return False

    print(f"[INFO] Testing Groq Whisper STT with file: {audio_file_path}...")
    try:
        # Point the client to Groq
        client = AsyncOpenAI(
            base_url="https://api.groq.com/openai/v1",
            api_key=api_key
        )
        
        # Open the audio file and send it to Groq's Whisper model
        with open(audio_file_path, "rb") as audio_file:
            transcription = await client.audio.transcriptions.create(
                model="whisper-large-v3", 
                file=audio_file,
                response_format="text"
            )
            
        print(f"\n[SUCCESS] Groq Whisper: Transcribed successfully!")
        print("-" * 50)
        print("Transcription Result:")
        print(transcription)
        print("-" * 50)
        return True
    except Exception as e:
        print(f"[FAIL] Groq Whisper: Connection failed with error: {e}")
        return False

async def main():
    print("=== STARTING STT CONNECTIVITY TEST ===")
    
    # Change this to the name of an actual audio file you have!
    sample_audio = "sample.mpeg" 
    
    success = await test_groq_whisper(sample_audio)
    
    if success:
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
