import speech_recognition as sr   #it is a library used to recognize voice nd convert the voice into text. Install by writing pip install speechrecognition pyaudio
print("SpeechRecognition imported successfully!")#testing speech recognition


def voice_to_text():#function to convert voice to text
        r=sr.Recognizer() #it is creating the speech recognizer


        with sr.Microphone(device_index=1) as m:#making the ,microphone the source to listen to the voice

            print("speak something, I m listening.....")

            recorded_voice=r.listen(m)

        try:
            text = r.recognize_google(recorded_voice)
            return text
        except Exception:
            return None
while True:
     text=voice_to_text()

     if text is not None:
          if text.lower() in ('stop','exit','quit'):
           print("you said:",text)
           break
          print("you said:",text)
     else:
          print("I did not understand what you said")
