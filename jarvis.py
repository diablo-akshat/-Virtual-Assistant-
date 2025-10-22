import pyttsx3
import speech_recognition as sr
import datetime
import wikipedia
import webbrowser
import os
import pywhatkit
import pyjokes
import requests
import json
#from software_paths import software_paths

engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(audio):
    engine.say(audio)
    engine.runAndWait()
    
def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!")
        
    elif hour>=12 and hour<16:
        speak("Good Afternoon!")
    
    else:
        speak("Good Evening!")
    
    assistant_name = "Jarvis"
    speak(f"I am {assistant_name}. How can I help you?")
    
def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
    
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        
    except Exception as e:
        print(f"Error: {e}")  
        print("Say that again please...")
        return "None"
    return query
        
        
def search_youtube(query):
    if query != "None":
        search_url = f"https://www.youtube.com/results?search_query={query}"
        speak(f"Searching YouTube for {query}")
        webbrowser.open(search_url)
        
def calculate(expression):
    try:
        result = eval(expression)
        return f"The result is {result}"
    except Exception as e:
        return "Sorry, I couldn't calculate that."
    
def put_computer_to_sleep():
    speak("Putting the computer to sleep. Goodbye!")
    os.system("powercfg -h off & rundll32.exe powrprof.dll,SetSuspendState Sleep")
    
        
if __name__ == '__main__':
    wishMe()
        
    while True:
    # if 1:
        query = takeCommand().lower()
            
        if 'wikipedia' in query:
            speak('Searching Wikipedia...')
            query = query.replace("Wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)
            
        elif 'open youtube' in query:
            speak('Opening YouTube')
            print('Opening YouTube')
            webbrowser.open("youtube.com")
            
        elif 'open google' in query:
            speak('Opening Google')
            print('Opening Google')
            webbrowser.open("google.com")
            
        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")
            
        elif 'open chat gpt' in query:
            speak('Opening Chat G-P-T')
            webbrowser.open("chatgpt.com")
            
        elif 'play' in query:
            song = query.replace('play','')
            speak('playing '+song)
            pywhatkit.playonyt(song)
            
        elif 'joke' in query:
            speak(pyjokes.get_joke())
            
        elif 'turn off' in query:
                speak('Good Bye Sir')
                print('Good Bye Sir')
                break
            
        elif "search for" in query and "in chrome" in query:
            search = query.split("search for")[1].split("in chrome")[0].strip()
            speak(f"Searching for {search} in Chrome...")
            chromepath = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
            webbrowser.get(f'"{chromepath}" %s').open_new(f"https://www.google.com/search?q={search}")
            
        elif "remember that" in query:
            speak ("What should i remember?")
            data = takeCommand()
            speak("you said me to remember" + data) 
            remember= open("data.txt", "w")
            remember.write(data)
            remember.close()
            
        elif "tell remember data" in query:
            remember = open("data.txt","r")
            speak("you said me to remember that " + remember.read())
            
        elif "youtube" in query:
            search_term = query.replace("search", "").replace("youtube", "").strip()
            search_youtube(search_term)
            
        elif 'open spotify' in query:
            speak('Opening Spotify')
            print('Opening Spotify')
            Path = software_paths.get("spotify")
            os.startfile(Path)
            
        elif 'open vs code' in query:
            speak('Opening vs code')
            print('Opening vs code')
            Path = software_paths.get("vscode")
            os.startfile(Path)
            
        elif 'open ms word' in query:
            speak('Opening Microsoft Word')
            print('Opening Microsoft Word')
            Path = software_paths.get("word")
            os.startfile(Path)
            
        elif 'set up my workspace' in query:
            speak('Setting up your workspace')
            print('Setting up your workspace')
            Path = software_paths.get("vscode")
            os.startfile(Path)
            webbrowser.open("https://www.youtube.com/watch?v=s-bZD3O3P80&list=PLZvnoQVNjVpAx6Hqhx4V0PRvXAgAKmIHr")
            webbrowser.open("https://chatgpt.com/")
            
        elif 'open pycharm' in query:
            speak('Opening pycharm')
            print('Opening pycharm')
            Path = software_paths.get("pycharm")
            os.startfile(Path)
            
        elif 'open whatsapp' in query:
            speak('Opening whatsapp')
            print('Opening whatsapp')   
            Path = software_paths.get("whatsapp")
            os.startfile(Path)
            
        elif 'open notepad' in query:
            speak('Opening notepad')
            print('Opening notepad')
            Path = software_paths.get("notepad")
            os.startfile(Path)
            
        elif "calculate" in query:
            expression = query.replace("calculate", "").strip()
            result = calculate(expression)
            print(result)
            engine.say(result)
            engine.runAndWait()
            
        elif "go to sleep" in query:
            put_computer_to_sleep()
            break
            
        elif "Jarvis are you there" in query:
            speak("At your service sir.")    
            
        elif "open instagram" in query:
            speak("opeining instagram")
            print('Opening instagram')
            