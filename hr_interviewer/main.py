import os
from dotenv import load_dotenv

def main():
    # Load environment variables from .env file
    load_dotenv()
    
    print("--- HR Interviewer Mock Agent ---")
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("Error: OPENAI_API_KEY is not set. Please check your .env file.")
        return

    print("Agent initialized and ready for configuration.")

if __name__ == "__main__":
    main()
