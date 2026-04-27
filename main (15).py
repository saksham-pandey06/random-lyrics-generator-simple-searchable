'''

                            Online Python Compiler.
                Code, Compile, Run and Debug python program online.
Write your code in this editor and press "Run" button to execute it.

'''

import random

lyrics = [
  "dekha tanu pahli pahli baar way",
    "hone laga dil way karar re",
    "tumko tumse h jaana",
    "kaho na pyaar hai kaho na..",
    "ye doshti hum nahi bhulenge",
    "bhulenge muger gum na bhulenge"
]
    

def generate_song(lines):
    print("🎵 Generated Song Lyrics 🎵\n")
    for i in range(lines):
        print(random.choice(lyrics))

generate_song(5)