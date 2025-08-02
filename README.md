# Jarvis - AI Voice Assistant

Jarvis is an AI-powered voice assistant that can perform various tasks like opening websites, playing music, fetching news, and answering questions using Google's Gemini AI.

## Features

- Voice recognition and text-to-speech
- Web browsing (Google, YouTube, LinkedIn, Facebook)
- Music playback from YouTube
- News fetching from NewsAPI
- AI-powered question answering using Google Gemini

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd jarvis
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up your API keys:
   - Rename the `.env.example` file to `.env`
   - Replace the placeholder values with your actual API keys:
     - `GOOGLE_API_KEY`: Get from [Google AI Studio](https://aistudio.google.com/)
     - `NEWS_API_KEY`: Get from [NewsAPI](https://newsapi.org/)

4. Run the application:
   ```
   python main.py
   ```

## Usage

1. Say "Jarvis" to activate the assistant
2. Give commands like:
   - "Open Google"
   - "Play believer"
   - "What's the news?"
   - "Explain quantum computing"

## Security Note

Never commit your `.env` file to version control. It's already added to `.gitignore` to prevent accidental commits of sensitive information.
