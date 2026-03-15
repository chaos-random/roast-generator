import random
import os
import time

print(".....welcome.....")
print(".....Mortal!.....") 
print("To the Roast generator")

time.sleep(3)
os.system("cls"if os.name=="nt"else"clear")


roasts=[
"{name}, You think you're mysterious but you're really just quiet\n",
"{name}, Your decisions are made by a dice roll you didn't even know existed\n",
"{name}, You're the human equivalent of autocorrect - sometimes helpful, sometimes chaos\n",
"{name}, Your brain runs on WiFi that occasionally disconnects\n",
"{name}, Your toxic trait is thinking you can code without googling everything\n",
"{name}, You give advice you'd never take and call it wisdom\n",
"{name}, You could've gone outside today but you chose to get roasted online\n",
"{name}, Your vibe is 'I'll do it later' and later never comes\n",
"{name}, You're the type to say 'I'm fine' and then post a sad song on their story\n",
"{name}, Your life is a mess but it's an aesthetic mess so it's okay\n",
"{name}, You're that friend who says 'I'm on my way' while still in bed\n",
"{name}, You give off 'I was gifted kid but now I'm burnt out' energy\n",
"{name}, You think you're complicated but you're really just inconsistent\n",
"{name}, You debug by crying and it surprisingly works sometimes\n",
"{name}, You have 15 tabs open and none of them are helping",
"{name}, Your vibe is 'kya pata yaar' and honestly mood\n",
"{name}, You have big dreams but small execution energy\n",
"{name}, Your attention span lasted longer than I expected, congratulations\n",
"{name}, You said you'd sleep early tonight. We both know that's a lie\n",
"{name}, You make plans like you're an extrovert and cancel like you're a professional.\n",
"{name}, You're not procrastinating, you're just waiting for the perfect moment that never seems to appear\n"
]

def type_writer(text):
    for letter in text:
        print(letter,end="",flush=True)
        time.sleep(random.uniform(0.02,0.05)) 
print()

def glitch_text():
         chars="*#$@&_-+/?!;:$753#-3#$8affhxgujndiojsxvkohgcfa479kvs%©®^¢¢^¥|•√`£÷§×∆×`~=✓™¢£\§"
         for i in range(12):
             line=" "
             for j in range(30):
                  line+=random.choice(chars)
             print(line)
time.sleep(2)

 
name=input("Enter your name: ")

command=" "
previous_roast=" "
while command !="escape":
    
    roast=random.choice(roasts)
    while roast==previous_roast:
        roast=random.choice(roasts)
    previous_roast=roast
        
    print("Analyzing subject.....")
    time.sleep(0.05)
    glitch_text()
    time.sleep(2)
    os.system("cls"if os.name=="nt" else "clear")
  
     
                 
    message=roast.format(name=name)
    type_writer(message)
    
    command=input("\nType 'escape' to stop the roast machine! ").lower()
    if command !="escape":
        print("\nNice try.....Mortal..\n")
    
    
print("\nFine you survive...for now..")    

