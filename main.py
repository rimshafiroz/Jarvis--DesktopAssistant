import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
import requests
from google import genai
from gtts import gTTS
import pygame
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = os.getenv("NEWS_API_KEY")

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3')

# Initialize pygame mixer
    pygame.mixer.init()

# Load the mp3 file
    pygame.mixer.music.load('temp.mp3')

# Play the mp3 file
    pygame.mixer.music.play()

# Keep the program running until the music stops playing
    while pygame.mixer.music.get_busy():
       pygame.time.Clock().tick(10)


    pygame.mixer.music.unload()
    os.remove('temp.mp3')                                               # Clean up the temporary file after playing

def aiProcess(command):
    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=command,
        
)
    return response.text

def processCommand(c):
    print(f"Processing command: {c}")
    if "open google" in c.lower():
         webbrowser.open("https://google.com")
    elif "open youtube" in c.lower():
         webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
         webbrowser.open("https://linkedin.com")
    elif "open facebook" in c.lower():
         webbrowser.open("https://facebook.com")
    elif c.lower().startswith("play"):
         song = c.lower().split(" ")[1]
         link = musicLibrary.music[song]
         webbrowser.open(link)


    elif any(word in c.lower() for word in ["news", "latest news", "headlines", "what's happening", "tell me the news"]):
         print("News command detected, fetching news...")
         r = requests.get(f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}")
         if r.status_code == 200:
              data = r.json()
              # Extract the articles
              articles = data.get("articles", [])
           
              # print the headlines
              for article in articles:
                   speak(article["title"])

    # elif "that's all" in command or "thank you" in command:
    #         stop_headlines = True
    #         speak("Okay, stopping headlines. What would you like me to do next?")

    else:
        # Let openAI handle the request
        # print("Command not recognized.")
        output = aiProcess(c)
        print(f"AI response: {output}")
        speak(output)
                   

if __name__ == "__main__":
    #  speak("Hello, I am your assistant. How can I help you today?")
       speak("Initializing Jarvis....")
while True:
    r = sr.Recognizer()
    print("Recognizing....")
    try:
        with sr.Microphone() as source:
            print("Listening...")
            audio = r.listen(source, timeout=4 , phrase_time_limit=1)
            word = r.recognize_google(audio)
            print(word.lower())
            if word.lower() == "jarvis":
                speak("Yes")
                print(f"Wake word detected: {word.lower()}")
                # Enter active mode to listen for commands continuously
                while True:
                    try:
                        with sr.Microphone() as source:
                            print("Jarvis Active... Listening for command")
                            audio = r.listen(source)
                            command = r.recognize_google(audio)
                            print(f"Command received: {command}")
                           
                            processCommand(command)
                    except Exception as e:
                        print(f"Error processing command: {e}")
                        
    except Exception as e:
        print(f"Error listening for wake word: {e}")
