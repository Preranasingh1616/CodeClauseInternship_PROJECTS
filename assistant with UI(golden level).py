# Importing the required libraries
import datetime as dt
import pyttsx3 as tts
import speech_recognition as sr
import webbrowser as web
import google.genai as genai
import os

class VoiceAssistant:
    def __init__(self, name = "Ether"):
        self.name = name
        self.client = genai.Client(api_key=os.environ['GEMINI_API_KEY']) 
        
        current_time = dt.datetime.now().hour
        
        if current_time < 12:
            greet_message = "Good morning, Sir"
        elif current_time < 17:
            greet_message = "Good afternoon, Sir"
        else:
            greet_message = "Good evening, Sir"
            
        self.text_to_voice(greet_message)
            
    def text_to_voice(self, text):
        print(f"{self.name} said: {text}")
        
        voice_engine = tts.init()
        voice_engine.say(text)
        voice_engine.runAndWait()
        
    def voice_to_text(self):
        r = sr.Recognizer()
        
        with sr.Microphone() as m:
            print(f"{self.name} said: I am listening, please say something")
            
            voice = r.listen(m)
            
            try:
                text = r.recognize_google(voice)
                return text
            except Exception:
                return None
            
    def question_to_answer(self, question):
        question = question.lower()
        if question in ('what is your name', 'what ise your name', "what's your name", 
            "whats your name", 'whats yor name', "what's yor name"):
            answer = f"My name is {self.name}, Sir"
        elif question in ('who are you', 'hu r u', "who r u", "hu are u", 'hu r you'):
            answer = "I am your voice assistant, Sir"
        elif question in ('how are you today', 'how are you', 'how are u', "how r u"):
            answer = "I am fine thank you. What about you, Sir?"
        elif question in ('who created you', 'who developed you', 'hu created you', 'hu developed you'):
            answer = "I am created by INCAPP"
        elif 'open google' in question:
            voice_assistant.text_to_voice("Opening Google")
            web.open("https://www.google.com")
            answer = "Google is opened now"
        elif 'open youtube' in question:
            voice_assistant.text_to_voice("Opening Youtube")
            web.open("https://www.youtube.com")
            answer = "Youtube is opened now"
        elif 'tell' in question or 'who' in question or 'what' in question or 'how' in question or 'when' in question or 'why' in question:
            answer = self.client.models.generate_content(model='gemini-2.5-flash', contents=question + " and keep it short") 
            is_generated_by_ai = True
            is_long_answer = False
            return answer, is_generated_by_ai, is_long_answer
        elif 'create' in question or 'write' in question or 'develop' in question or 'define' in question:
            answer = self.client.models.generate_content_stream(model='gemini-2.5-flash', contents=question)
            is_generated_by_ai = True
            is_long_answer = True
            return answer, is_generated_by_ai, is_long_answer
        else:
            answer = "I don't know about it, Sir?"
        is_generated_by_ai = False
        is_long_answer = False
        return answer, is_generated_by_ai, is_long_answer
        
voice_assistant = VoiceAssistant()

while True:

    question = voice_assistant.voice_to_text()

    if question is not None:
        if question in ('stop', 'stop please', 'please stop', 'stop now', 'exit', 'please exit', 'exit please', 'quit', 'quit please', 'please quit'):
            print(f"You said: {question}")
            break
        print(f"You asked: {question}")
        answer, is_generated_by_ai, is_long_answer = voice_assistant.question_to_answer(question)
        if is_generated_by_ai and not is_long_answer:
            answer = answer.text
            if '*' in answer:
                answer = answer.replace("*", "")
            if '#' in answer:
                answer = answer.replace("#", "")
            voice_assistant.text_to_voice(answer)
        elif is_generated_by_ai and is_long_answer:
            voice_assistant.text_to_voice("Please wait, I am just getting your answer, Sir")
            for part in answer: 
                part = part.text
                if '*' in part:
                    part = part.replace("*", "")
                if '#' in part:
                    part = part.replace("#", "")
                print(part)
            voice_assistant.text_to_voice("End of your answer, Sir")
        else:
            voice_assistant.text_to_voice(answer) 
    else:
        voice_assistant.text_to_voice("I didn't understand what you said, Sir")

voice_assistant.text_to_voice("I am leaving now, Sir")