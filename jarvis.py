import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser

# ജാർവിസിന്റെ ശബ്ദം സെറ്റ് ചെയ്യുന്നു
engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id) 

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def greet_me():
    speak("Hello Boss, I am Jarvis. How can I help you today?")

def take_command():
    r = sr.Recognizer()
    # ഇവിടെ നമ്മൾ മൈക്രോഫോൺ കൃത്യമായി ഡിഫൈൻ ചെയ്യുന്നു
    mic = sr.Microphone()
    
    print("Listening...")
    with mic as source:
        r.pause_threshold = 1
        # ബാക്ക്ഗ്രൗണ്ടിലെ ശബ്ദങ്ങൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും
        r.adjust_for_ambient_noise(source, duration=1)
        audio = r.listen(source)

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception as e:
        print("Say that again please...")
        return "None"
    return query.lower()

# പ്രധാന ലൂപ്പ്
if __name__ == "__main__":
    greet_me()
    while True:
        query = take_command()

        if 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")

        elif 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        elif 'open youtube' in query:
            webbrowser.open("youtube.com")
            speak("Opening YouTube")

        elif 'exit' in query or 'stop' in query:
            speak("Goodbye Boss. Have a great time!")
            break