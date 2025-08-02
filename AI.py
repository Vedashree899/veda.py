import datetime
import os
import sys
import time
import webbrowser
import pyautogui
import pyttsx3
import speech_recognition as sr
import json
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprossesing.sequence import pad_sequences
import random
import numpy as np
import psutil

with open("intents.json") as file:
    data = json.load(file)

model = load_model("chat_model.h5")

with open("tokenizer.pkl","rb") as f:
    tokenizer=pickle.load(f)

with open ("label_encoder.pkl","rb") as encoder_file:
    label_encoder=pickle.load(encoder_file)

def initialize_engine():
    engine = pyttsx3.init("sapi5")
    voices = engine.getProperty('voices')
    engine.setProperty('voice',voice[1].id)
    engine.getProperty('rate')
    engine.setproperty('rate',rate-50)
    engine.getProperty('volume')
    volume = engine.setProperty('volume',volume+0.25)
    return engine

def speak():
    engine = initialize_engine()
    engine.say(text)
    engine.runAndwait()

def command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noice(source, duration=0.5)
        print("Listening.....",end="", flush=True)
        r.pause_threshold=1.0
        r.phrase_threshold=0.3
        r.sample_rate = 48000
        r.dynamic_energy_threshold=True
        r.operation_timeout=5
        r.non_speaking_duration=0.5
        r.dynamic_energy_adjustment=2
        r.energy_threshold=4000
        r.phrase_time_limit = 10
        print(sr.Microphone.list_microphone_names())
        audio = r.listen(source)
    try:
        print("\r" ,end="",flush=True)
        print("Recognizing.......",end="",flush=True)
        query = r.recognice_google(audio, language='en-in')
        print("\r",end="",flush=True)
        print(f"User said :{query}\n")
    except Exception as e:
        print("Say again please")
        return"none"
    return query

def cal_day():
    day  = datetime.datetime.today().weekday() + 1
    day_dict={
        1:"Sunday",
        2:"Monday",
        3:"Tuesday",
        4:"Wednesday",
        5:"Thursday",
        6:"Friday",
        7:"Saturday"
    }
    if day in day_dict.keys():
        day_of_week = day_dict[day]
        print(day_of_week)
        return day_of_week

def wishMe():
    hour = int(datetime.datetime.now().hour)
    t = time.strftime("%I:%M:%p")
    day = cal_day()

    if(hour>=0) and (hour<=12) and ('AM' in t) :
        speak("Good morning Pugazh, It's{day} and the time is {t}")
    elif(hour>=12) and (hour<=18) and ('PM' in t ):
        speak("Good Afternoon Pugazh, It's{day} and the time is {t}")
    else:
        speak("Good Evening Pugazh, It's{day} and the time is {t}")

def social_media(command):
    if 'facebook'in command:
        speak("opening your facebook account")
        webbrowser.open("http://www.facebook.com/")
    elif 'whatsapp' in command:
        speak("Opening your whatsapp account")
        webbrowser.open("https//web.whatsapp.com/")
    elif 'discord' in command:
        speak("Opening your Discord server")
        webbrowser.open("https://discord.com/")
    elif 'instagram' in command:
        speak("Opening your instagram account")
        webbrowser.open("https://www.instagram.com/")
    else:
        speak("record not found")

def shedule():
    day = cal_day.lower()
    speak("Boss today's shedule is ")
    week={
        "Monday":"starts from 9:00 at first you have Object oriented programming, second you have descrite mathematics ",
        "Tuesday":"a",
        "Wednesday":"b",
        "Thursday":"c",
        "Friday":"d",
        "Saturday":"e",
        "Sunday":"f"
    }
    if day in week.keys():
        speak(week[day])
def openaApp(command):
    if "calculator" in command:
        speak("opening calculator")
        so.startfile('c:\\Windows\\System32\\calc.exe')
    elif "notepad" in command:
        speak("opening notepad")
        so.startfile('c:\\Windows\\System32\\ notepad.exe')
    elif "paint" in command:
        speak("opening paint")
        so.startfile('c:\\Windows\\System32\\mspaint.exe')

def closeApp():
    if "calculator" in command:
        speak("closing calculator")
        so.system('taskkill/f/im calc.exe')
    elif "notepad" in command:
        speak("closing notepad")
        so.system('taskkill/f/im notepad.exe')
    if "paint" in command:
        speak("closing paint")
        so.system('taskkill/f/im mspaint.exe')

def browsing(query):
    if 'google' in query :
        speak("Boss , what should I do for you")
        s = command().lower()
        webbrowser.open(f"{s}")
    #elif 'edge' in query:
       # speak("openning your microsoftedge")
        #os.startfile()
def condition():
    usage = str(psutil.cpu_percent())
    speak(f"CPU is at {usage} percentage")
    battery = psutil.sensors_battery()
    percentage = battery.percent
    speak(f"Boss our system haveing {percentage}percentage  battery")

    if percentage >= 75 :
        speak("Boss we are having enough charge to continue our process")
    elif percentage >= 40 and percentage < 75:
        speak("Boss we should connect our system to charging point to charge our battery")
    else:
        speak("Boss we have very low power, please connect to charge to charging otherwise our system will turn off...")



if __name__=="__main__":
    wishMe()
    while True:
        query = command().lower()
        query = input("Enter the command->")
        if('facebook' in query) or ('discord' in query) or ('whatsapp' in query) or('instagram' in query):
            social_media(query)
        elif("university time table" in query) or ("shedule" in query):
            shedule()
        elif("volume up" in query) or ("increase volume" in query):
            pyautogui.press("volumeup")
            speak(" volume increased")
        elif("volume down" in query) or ("decrease volume" in query):
            pyautogui.press("volumedown")
            speak(" volume decreased")
        elif("volume mute" in query) or ("mute the sound" in query):
            pyautogui.press("volume mute")
            speak(" volume muted")
        elif("open calculator" in query) or ("open notepad" in query) or ("open paint" in query):
            openApp(query)
        elif("close calculator" in query) or ("close notepad" in query) or ("close paint" in query):
            closeApp(query)
        elif("what" in query) or ("who" in query) or ("how" in query) or ("hi" in query) or("thanks" in query):
            padded_sequences = pad_sequences(tokenizer.text_to_sequences([query]), maxlen=20, truncating='po')
            result = model.predict(padded_sequences)
            tag = label_encoder.inverse_transform([np.argmax(result)])

            for i in data['intents']:
                if i ['tag'] == tag:
                    print(np.random.choice(i['responses']))
        elif("google" in  query) or ("open edge" in query):
            browsing(query)
        elif("System condition" in query) or ("Conditon of the System" in query):
            speak("Cheaking the system condition ")
            condition()
        elif("exit" in query):
            sys.exit()