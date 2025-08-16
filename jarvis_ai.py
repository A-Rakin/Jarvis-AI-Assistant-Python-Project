import pyttsx3
import datetime
import wikipedia
import speech_recognition as sr

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)   # try voices[0] or voices[1]
engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)

def speak(audio):
    print("Speaking:", audio)   # debug log
    engine.say(audio)
    engine.runAndWait()

def tell_time():
    speak("Welcome Back Sir!")
    Time = datetime.datetime.now().strftime("%I:%M:%S")
    speak(f"The current time is {Time}")  

tell_time()

import wikipedia

def wiki():
    query = "google"   # or get from input/voice
    query = query.strip().replace('"', '').replace("'", '')  # remove unwanted quotes

    try:
        results = wikipedia.summary(query, sentences=2, auto_suggest=True, redirect=True)
        speak("According to Wikipedia")
        print(results)
        speak(results)
    except wikipedia.exceptions.PageError:
        speak(f"Sorry, I could not find any page about {query}. Please try another topic.")
    except wikipedia.exceptions.DisambiguationError as e:
        speak("The topic is too broad. Did you mean one of these?")
        print(e.options[:5])
        speak(", ".join(e.options[:5]))
    except Exception as e:
        speak("Something went wrong.")
        print("Error:", e)


wiki()

def takecommand():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening....")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print('Recognizing......')
        query = r.recognize_google(audio, language = 'en')
        print(f"you said {query}\n")
        
    except Exception as e:
        print(e)
        print("Say it Again....")
        speak("Say it Again...")
        return "none"
    return query

takecommand()


