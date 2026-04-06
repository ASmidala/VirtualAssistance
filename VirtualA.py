import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import pyjokes
import sys

# --- Setup ---
listener = sr.Recognizer()
engine = pyttsx3.init()
voices = engine.getProperty('voices')

# Set Melinda's voice
if len(voices) > 1:
    engine.setProperty('voice', voices[1].id)


def talk(text):
    print(f"Melinda: {text}")
    engine.say(text)
    engine.runAndWait()


def take_command():
    command = ""
    try:
        with sr.Microphone() as source:
            print('Listening for "Melinda"...')
            listener.adjust_for_ambient_noise(source, duration=0.7)
            # Increased phrase_time_limit so she can hear long sentences
            voice_data = listener.listen(source, timeout=None, phrase_time_limit=10)

            # Using Google standard (Auto-detects speech patterns well)
            raw_speech = listener.recognize_google(voice_data)
            raw_speech = raw_speech.lower()

            if 'melinda' in raw_speech:
                # This captures everything SAID AFTER the word 'melinda'
                command = raw_speech.split('melinda')[-1].strip()
                print(f"Captured Command: {command}")
            else:
                # If she hears talking but no "Melinda", she stays quiet
                return ""

    except sr.UnknownValueError:
        pass
    except Exception as e:
        print(f"System Error: {e}")

    return command


def run_melinda():
    command = take_command()

    # If the wake word wasn't said, just loop back
    if not command:
        return

    # --- ACTION LOGIC ---
    # Now Melinda looks for keywords anywhere in your "anyword" sentence

    if 'play' in command:
        song = command.replace('play', '').strip()
        talk(f'Okay, I am putting on {song} for you.')
        pywhatkit.playonyt(song)

    elif 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        talk(f'The time is currently {time}.')

    elif 'who is' in command or 'what is' in command or 'tell me about' in command:
        # Cleans the sentence to find the subject
        search = command.replace('who is', '').replace('what is', '').replace('tell me about', '').strip()
        try:
            talk(f"Searching for {search}...")
            info = wikipedia.summary(search, sentences=1)
            talk(info)
        except:
            talk("I heard your request, but I couldn't find a specific Wikipedia entry for that.")

    elif 'joke' in command:
        talk("Here is a good one:")
        talk(pyjokes.get_joke())

    elif 'stop' in command or 'exit' in command or 'goodbye' in command:
        talk('Understood. Shutting down system. Goodbye!')
        sys.exit()

    else:
        # If you said "Melinda" followed by something random she doesn't know
        talk(f"I heard you say '{command}', but I don't have a specific action for that yet. Should I search the web?")


# --- Execution ---
if __name__ == "__main__":
    print("System Standby. Say 'Melinda' to trigger.")
    while True:
        run_melinda()