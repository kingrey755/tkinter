import speech_recognition as sr
import pyttsx3 
import sys

engine = pyttsx3.init()
engine.setProperty("rate",125)

recognizer = sr.Recognizer()



def capture_voice_input():
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)
    return audio

def convert_voice_to_text(audio):
    try:
        global text
        text = recognizer.recognize_google(audio)
        print("You said: " + text)
    except sr.UnknownValueError:
        text = ""
        print("Sorry, I didn't understand that.")
    except sr.RequestError as e:
        text = ""
        print("Error; {0}".format(e))
    return text


def talk():
    engine.say(text)
    engine.runAndWait()

def process_voice_command():
    talk()
    return False

def main():
    end_program = False
    while not end_program:
        audio = capture_voice_input()
        text = convert_voice_to_text(audio)
        end_program = process_voice_command()

if __name__ == "__main__":
    main()