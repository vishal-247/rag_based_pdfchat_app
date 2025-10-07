# Gemini API testing

This small script demonstrates loading an API key from a `.env` file and calling the Google Gemini client.

Setup

1. Create a virtual environment (optional but recommended):

   ```powershell
   python -m venv .venv; .\.venv\Scripts\Activate.ps1
   ```

2. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and add your key:

   ```powershell
   copy .env.example .env
   # then edit .env and replace the placeholder key
   ```

4. Run the script:

   ```powershell
   python .\gemini-api_testing.py
   ```

Notes

- The script reads `GEMINI_API_KEY` from the environment. If not set it will exit with a helpful message.
- If you prefer not to store the key in a .env file, set the environment variable directly in your OS.
