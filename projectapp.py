import csv
import pandas as pd
import streamlit as stre
import urllib.parse

right, centre_column, left,  = stre.columns([1,2,1])

with centre_column:
    stre.title("Chatty Debater.")
    stre.write("Tournaments and Learning resources repository!!")

stre.divider()
sheet = "https://docs.google.com/spreadsheets/d/1R9s3MAh1H_7rJ9NQhO18p6o7bvekrIDTk27l7emXk6o/export?format=csv"
schooltab = "https://docs.google.com/spreadsheets/d/1R9s3MAh1H_7rJ9NQhO18p6o7bvekrIDTk27l7emXk6o/export?format=csv&gid=1594377289"
deb = pd.read_csv(sheet, header=7, on_bad_lines='skip')
deb2 = pd.read_csv(schooltab, header=5, on_bad_lines='skip')
deb3 = pd.concat([deb, deb2], ignore_index=True)
tournaments = deb3.to_dict(orient="records")

case1 = "Look for Tournaments"
case2 = "Develope Skills"
case3 = "Select"

found = False
turn = False
turn2 = False

username = stre.text_input("Hello, What is your name?")
if username:
    stre.write(f"Okay, {username}! Ready to become a dino?")
    turn = True 
    
    if turn == True:
        choice1 = stre.selectbox("What do you want to do, today?", ["Select", "Look for Tournaments", "Develope Skills"])
        if choice1 == case1:
                stre.subheader("okay, what type of tournaments you want to see?")
                choice2 = stre.selectbox("What format of tournaments?", ["Select", "BP", "WSDC", "AP"])
                
                if choice2 != case3:
                    timerange = stre.text_input("On what specific dates you are looking for? e.g 2-3 May or June")
                    turn2 =True
                    stre.write(f"Showing results for: {choice2} tournaments around {timerange}....")
                
                for t in tournaments:
                    
                    format1 = choice2 in str(t.get("Format"))
                    date2 = True
                    
                    if turn2 == True:
                        date2 = str(timerange).lower().strip() in str(t.get("Date")).lower()
                    
                    if format1 and date2:            
                        with stre.container(border=True):
                                stre.write(f"Tournament: {t['Competition Name']}")
                                stre.write(f"Location: {t['Online/In Person']}")
                                stre.write(f"Registration Fee: {t['Fees']}")
                                stre.write(f"time zone: {t['Timezone']}")
                                stre.write(f"Weekend: {t['Date']}")
                                
                                name1 = str(t.get('Competition Name'))
                                date3 = str(t.get('Date'))
                                share1 = f"Official Date: {date3}"
                                sharename = urllib.parse.quote(name1)
                                sharedate = urllib.parse.quote(date3)
                                calendar = f"https://calendar.google.com/calendar/render?action=TEMPLATE&text={sharename}&details={sharedate}"
                                stre.link_button(f"Add to Calendar", calendar)
                                
                        
                                found = True
                                    
                  
                                
                          
        if found == False:
            stre.write("Please Make Selections")
    if choice1 == case2:
        stre.write("Wait for the program to be developed more")


        if choice1== case2:
            stre.subheader("Debate Resource Library!!")
            resourceurl = "https://docs.google.com/spreadsheets/d/1FkJ7FlD64-Kga9kwHVgm863lJTnmeC3abbwleCIQ9vY/export?format=xlsx"
            options =["Select", "Beginner Fundamentals", "Matter","Case Construction and Prep","Argument Construction","Engagement","Strategy","Adjudication","Speaker Roles","Framing and Manner"]
            choice3 = stre.selectbox("What kind of resources do you want?", options)
   
            if choice3 != "Select":
       
                stre.write(f"Here are the resources for: {choice3}")
                stre.write("Await Further Developement!")