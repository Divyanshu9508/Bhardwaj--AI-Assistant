import pyttsx3
import speech_recognition as sr
import webbrowser
import datetime

# 1. Bolne wali machine ko taiyar karna
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# 2. Assistant ka Welcome Message (Aapka aur uska naam)
speak("Hello Divyanshu Sir! Main Bhardwaj hoon, aapka personal AI assistant. Main aapki kya madad kar sakta hoon?")

# 3. Mic se aawaz sunne ka function
def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nBhardwaj sun raha hai...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)

    try:
        print("Samajh raha hoon...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"Aapne kaha: {query}\n")
    except Exception as e:
        return "None"
    return query.lower()

# 4. Asli Logic (If-Else ka khel)
while True:
    command = take_command()

    # Agar aap "Bhardwaj" bolkar kuch puchenge tabhi yeh kaam karega
    if "bhardwaj" in command:
        
        if "youtube" in command:
            speak("Ji Sir, Youtube khol raha hoon.")
            webbrowser.open("youtube.com")
            
        elif "google" in command:
            speak("Sure Sir, Google khol raha hoon.")
            webbrowser.open("google.com")
            
        elif "time" in command:
            strTime = datetime.datetime.now().strftime("%I:%M %p") # 12-hour format format ke liye
            speak(f"Divyanshu sir, abhi samay ho raha hai {strTime}")
            
        elif "stop" in command or "bye" in command:
            speak("Goodbye Divyanshu sir! Have a great day ahead.")
            break
            
        else:
            speak("Ji sir, maine aapki aawaz suni, par mujhe command samajh nahi aayi.")
    