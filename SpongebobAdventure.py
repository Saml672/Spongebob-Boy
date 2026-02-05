import time
import sys

def slow_print(text, delay=0.09):
    """
    Prints text like it's being typed out, letter by letter.
    """
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()  # new line after printing

def narrate(text, pause=2):
    """
    Prints text sentence by sentence with a pause between sentences.
    """
    sentences = text.split('.')
    for sentence in sentences:
        sentence = sentence.strip()
        if sentence:
            slow_print(sentence + ".")  # typewriter effect per sentence
            time.sleep(pause)

def secret_backstory():
    lines = [
        "March 15, 2000. I was supposed to be watching the machine",
        "I only looked away for a second. When I looked down Mr Krabs was gone.",
        "",
        "I was in jail the following morning. Muffled words that sounded like murderer, sicko, and monster.",
        "I went to court. They said it was an accident.",
        "They said I was free to go. No one clapped. No one looked at me.",
        "I kept calling Patrick’s name anyway.",
        "Sometimes I waited outside his rock until it got dark.",
        "",
        "He never came out.",
        "Sandy didn’t answer when I called. People avoided me. The Krusty Krab didn’t open again.",
        "",
        "And then… someone broke into my house and took Gary.",
        "I kept filling his bowl.",
        "I kept listening for his meow.",
        "The house stayed quiet.",
        "It stayed quiet for a long time.",
        "They didn’t take him because they needed him. They took him because they thought I didn’t deserve anything.",
        "",
        "I kept telling myself I was innocent.",
        "The words stopped meaning anything.",
        "Even I didn’t believe them anymore.",
        "I didn’t want power.",
        "I wanted the noise to stop.",
        "I wanted to feel safe again.",
        "I didn’t notice when safety turned into a cage.",
        "And control felt like safety.",
        "Maybe then I’ll be free.",
        "I keep telling myself that.",
        "",
        "It hasn’t worked yet.",
    ]
    
    for line in lines:
        narrate(line, pause=2)
    
    input("\n[Goodbye.]")


RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
GRAY = "\033[90m"
RESET = "\033[0m"

def space():
    print()

def divider():
    print("\n" + "-" * 45 + "\n")

def death_screen(reason):
    divider()
    print(RED + "💀 YOU DIED 💀" + RESET)
    space()
    print(reason)
    space()
    print(GRAY + "Bikini Bottom remains hollow and gray." + RESET)
    divider()

def win_screen(reason):
    divider()
    print(YELLOW + "👑 YOU WON 👑" + RESET)
    space()
    print(reason)
    space()
    print(BLUE + "Are you happy with your choice?" + RESET)
    divider()


# Shell scene template
"""
    "": {
        "text": "",
        "choices": {
            "A": "",
            "B": "",
            "C": ""
        }
    },

    
# this is for deaths 
"death_reason": "It ends there. No one to save the poor helpless fish."  

# this is for wins
"win_reason": "Billonaire's wet dream" 

"""
# The scenes and the data

scenes = {
    "start": {
        "text": "You arrive in the Bikini Bottom. \nThe fish look hollow and dead like husks. \nthe water foggy and corol gray.\nIs spongebob real? \nA) yes \nB) no ",
        "choices": {
            "A": "fight",
            "B": "nonexistence",
            "MAYBE": "the truth"
        }
    },

    "fight": {
        "text": "\nOH OKAY MAKES SENSE. Now you have to fight him >:) \nSpongebob swings on you. What will you do? \nA) kick \nB) fool \nC) pray ",
        "choices": {
            "A": "kick",
            "B": "fool",
            "C": "pray"
        }
    },
    "nonexistence": {
        "text": "The beings of evil consume you for your foolishness. You become a slave of time.",
        "choices": {},
        "death_reason": "You should believe in something man."
    },
    "pray": {
        "text": "There is no God in this world idiot. Spongebob slices your head off when you pray.",
        "choices": {},
        "death_reason": "It ends there. No one to save the poor helpless fish."
    },
    "kick": {
        "text": "\nSpongebob's nose breaks in and he lets out a screech. Suddenly all the fish around you turn into mega titan monsters.\nSpongebob's dazed nows your chance to finish this? \nA) roundhouse kick \nB) bubblebass special \nC) patrick cut \nD) sandy cheeks",
        "choices": {
            "A": "roundhouse kick",
            "B": "bubblebass special",
            "C": "patrick cut",
            "D": "sandy cheeks"
        }
    },
    "roundhouse kick": {
        "text": "It was super sick. But... Spongebob dodges it and kicks you in the balls. You fall to your knees and die of embarassment.",
        "choices": {},
        "death_reason": "oof. You really suck at this.." 
    },
        "patrick cut": {
        "text": "It was super sick. But... Spongebob dodges it and kicks you in the balls. You fall to your knees and die of embarassment.",
        "choices": {},
        "death_reason": "Dude your crush was watching noooooo" 
    },
        "sandy cheeks": {
        "text": "Ew. You're so disgusting that Spongebob is blinded by it. You use this chance to escape. Not without the titans slightly judging you.\nWhat will you do now you disgusting freak? \nA)cry \nB)flirt \nC)rock",
        "choices": {
            "A": "cry",
            "B": "flirt",
            "C": "rock"
        }
    },
        "cry": {
        "text": "You ball your eyes out hoping that somehow makes the situation better. Instead the titans play volleyball with you. That coulda been a lot better.",
        "choices": {},
        "death_reason": "Weakness doesn't go over well in the Bikini Bottom"
    },
        "flirt": {
        "text": "You put on lipstick and do your lashes. You tell Spongebob he's a sexy square and his titan army is charming. Spongebob proceeds to knock you out and tell his titan gang friends before hoes.",
        "choices": {},
        "death_reason": "Oh yeah I forgot to tell you Spongebobs married. Oops."
    },
        "rock": {
        "text": "You grab a rock and start smashing spongebobs head in. It starts to work but you ignored the big elephant in the room. The titans eat you alive and your screams broadcast to the other fish over radio.",
        "choices": {},
        "death_reason": "I like your sprit but the execution was flawed :("
    },
        "bubblebass special": {
        "text": "The pickles make him drop to the ground shaking with PTSD. You see a sword. Or you could be badass and try to beat him to death instead? \nA) sword \nB) punch",
        "choices": {
            "A": "sword",
            "B": "punch",
        }
    },
        "fool": {
        "text": "You tell spongebob about a new sickness going around called Ligma. He takes the bait like a LOSER. Ligma balls spongebob. He strangles you to death. Ouch.",
        "choices": {},
        "death_reason": "Worth it."
    },
        "sword": {
        "text": "Good Choice. His skins mushy, eyes red, teeth yellow and chipped, hands on ears he screeches as your sword comes down. The titans start closing in. You decide to flee. But to where though? \nA)Graveyard \nB)Krusty Krab \nC)Rock Bottom",
        "choices": {
            "A": "Graveyard",
            "B": "Krusty Krab",
            "C": "Rock Bottom"
        }
    },
        "Graveyard": {
        "text": "Wait Seriously? You picked the Graveyard? Uh. Well. As you arrive night falls and its pitch black. \nEverything seems okay till you hear footsteps. Before you know it a cold knife slides across your neck ending your life.",
        "choices": {},
        "death_reason": "Maybe don't be emo next time."
    },
        "Krusty Krab": {
        "text": "You arrive at the famous resturant of Eugene Krabs. The building broken and decaying. Searching the rubble you find a fractured crab claw and a broken safe. \nA) Search Further \nB) Chum Bucket",
        "choices": {
            "A": "Search Further",
            "B": "Chum Bucket",
        }
    },
        "Chum Bucket": {
        "text": "As you walk to the chum bucket you are shot by a death laser. It seems Plankton doesn't like visiters.",
        "choices": {},
        "death_reason": "Well look at the brightside? At least Spongebob can't kill you now!"
    },
        "Search Further": {
        "text": "You keep searching for anything of value. Thats when you find the krabby patty formula. \nIts surpising this was left out in the open. This gives you an idea. \nA) sell it to Plankton",
        "choices": {
            "A": "sell it to Plankton"
        }
    },
        "sell it to Plankton": {
        "text": "You walk to the chum bucket and get passed the laser. Plankton eagerly wants the formula and you sell it for a ton of cash. Now with this cash you have some options. \nA) hitman \nB) move",
        "choices": {
            "A": "hitman",
            "B": "move"
        }
    },
        "hitman": {
        "text": "You pay a band of hitman to assassinated spongebob. After waiting 2 long weeks you see on the news spongebob has passed away in a car crash. Ironic. \nThis lets you move in and buy all the land he owned. You don't really care about the people. \nYou're just rich now. So thats sweet. Time to price gouge your tenants.",
        "choices": {},
        "win_reason": "Billonaire's wet dream"
    },
        "move": {
        "text": "You move away from the bikini bottom with your new found wealth. Good choice! Why should you deal with the corruption when your rich! \nYou live out your days in sandy glutch and make a good successful business. Start a family and become famous.",
        "choices": {},
        "win_reason": "IMO this is the smartest route"
    },
        "punch": {
        "text": "\nYou hit Spongebob in the eye and then the stomach. You jump him screaming. YEAH AND GIMME THAT HAT. THEM SHOES LOOK MAD NICE BOY. Spongebob opens his mouth to scream. \nA) cover mouth \nB) punch teeth in",
        "choices": {
            "A": "cover mouth",
            "B": "punch teeth in",
        }
    },
        "cover mouth": {
        "text": "When you smack your hand on his mouth it prevents his scream. \nHowever, he bites down injuring your palm. \nHe pulls out his knife and tries to stab you. How will you dodge? \nA) left \nB) right \nC) up \nD) down",
        "choices": {
            "A": "left",
            "B": "right",
            "C": "up",
            "D": "down"
        }
    },
        "up": {
        "text": "Why the fuck did you jump? He stabs your stomach causing you to fall letting him repeatling stab you to death. One fish caught it on video and now its a meme.",
        "choices": {
        },
        "death_reason": "Bro it got 100 Million views 💀."
    },
        "down": {
        "text": "You duck just enough that his knife sinks into your neck. You forgot to squat down fully. Huh.",
        "choices": {
        },
        "death_reason": "Use common sense dumb ah"
    },
        "left": {
        "text": "You dodge left and then do a swing kick breaking spongebobs back rending him unconsious. \nHowever a band of fish knights come to his aid. \nConsidering you don't have a weapon this could get ugly. \nA) deception \nB) UwU",
        "choices": {
            "A": "deception",
            "B": "UwU",
        }
    },
        "deception": {
        "text": "You throw out a clone of yourself and go invisible. You take spongebob and sneak past toward the krusty krab. \nNo one seems to be there. You tie him up. This is your chance to finish this. \nA) turn in \nB) farm",
        "choices": {
            "A": "turn in",
            "B": "farm"
        }
    },
        "UwU": {
        "text": "Uh okay.. You moan like a cat girl and the fish look confused. \nThe ground begins to shake as you see a fat discord mod on the horizon. \nHe snatches you up and makes you his wife. Was this the ending you wanted?",
        "choices": {
        },
        "death_reason": "You disgust me."
    },
        "turn in": {
        "text": "You sell Spongebob to Miss Puff. For some reason she wanted him? You never hear from him again. Job is done and you get paid handsomely. ",
        "choices": {
        },
        "win_reason": "Legend says the Sponge could be heard from the hills." 
    },
        "farm": {
        "text": "You repeatingly kill spongebob over and over to get his special legendary. \nYou seem to know the ancient art of the vault hunter. You get his old reliable net. \nThen you sell it and buy a house in the bikini bottom. \nLiving out your days and marry Sandy. \nDam you stole his girl too? Oh shit and your million dollar business idea worked out. \nThis is by far the best ending.",
        "choices": {
        },
        "win_reason": "OMG THATS AMAZING! I'M SO EXCITED FOR YOU! I'LL GO TELL ROLAND. Oh wait." 
    },
        "right": {
        "text": "You dodge to the right and break spongebobs ankles. He gets mad and challenges you to a basketball match \nA) accept \nB) decline",
        "choices": {
            "A": "accept",
            "B": "decline"
        }
    },
        "accept": {
        "text": "oooo everyone gathers around and the match begins with spongebob going for a lay up. He trips on his shoes and eats shit. Bro shouldn't have gone for the lay up. You grab the ball. \nA) shoot \nB) style",
        "choices": {
            "A": "shoot",
            "B": "style"
        }
    },
        "decline": {
        "text": "Everyone around you boos and you lose a ton of aura. Even when you do manage to chase and kill spongebob no one hails you as a hero. \nThey just write that Chad the cool kid killed him. Then they give him all the glory. Ouch.",
        "choices": {
        },
        "death_reason": "Hey man. You blow in from stupid town?" 
    },
        "shoot": {
        "text": "You make the shot and then see in the corner of your eye. Oh fuck. Its double rim. \nThe ball bounces off hitting you in the face hard. You die from embarassement.",
        "choices": {
        },
        "death_reason": "RDC WARNED US BRO CMON." 
    },
        "style": {
        "text": "You turn around and throw the ball backwards. It somehow lands in and the crowd goes wild. \nSpongebob loses his loyal followers and power leaving him poor. He soon dies on the streets while you become the new leader. Wow how nice!",
        "choices": {
        },
        "win_reason": "Fish people rally around cool leaders pretty quick." 

    },
        "Rock Bottom": {
        "text": "Okay this was the worst choice. But you press on this extremely dark place. Not another fish in sight. Theres gotta be something around here? Wait! You see something shining in the rubble of a house. \nA) reach for it \nB) Nah",
        "choices": {
            "A": "reach for it",
            "B": "nah"
        }
    },
        "reach for it": {
        "text": "You find an engraved revolver. It reads Sam.co on the side? Bullets look odd but it could kill spongebob. You find a note that reads WHATEVER YOU DO DONT SHOOT THIS GUN PLEASE! A) Find Spongebob B) Destroy Gun",
        "choices": {
            "A": "Find Spongebob",
            "B": "Destroy Gun"
        }
    },
        "nah": {
        "text": "Wait what? But i'm giving you the obvious choice! Just pick up the shiny item! \nA) Nope",
        "choices": {
            "A": "nope",
        }
    },
        "nope": {
        "text": "SERIOUSLY? IS THIS A JOKE? PICK UP THE ITEM! \nA) Noooope",
        "choices": {
            "A": "Noooope",
        }
    },
        "Noooope": {
        "text": "Are you just ragebaiting me? Seriously? \nA) What Nooo",
        "choices": {
            "A": "What Nooo"
        }

    },
        "What Nooo": {
        "text": "You're dick shrinks 900 inches and you die instantly.",
        "choices": {
        },
        "death_reason": "NEVER CROSS ME AGAIN!" 
    },
        "Find Spongebob": {
        "text": "You head back to his pineapple house. You find him on a throne with titans praying. \nHe doesn't notice you. Maybe this is you're chance to get the jump on him? \nA) sneak \nB) guns blazing",
        "choices": {
            "A": "sneak",
            "B": "guns blazing"
        }
    },
        "Destroy Gun": {
        "text": "You grab a rock and try to smash the revolver into pieces. \nIt causes a world ending explosion extincting everything in the universe. Good job bro...",
        "choices": {
        },
        "death_reason": "Sam.co's Ceo sends his condolences. Then boards his private yacht." 
    },
        "sneak": {
        "text": "Good choice. The revolver would be too loud anyway. \nYou sneak around the throne around to the back of his pineapple. East of you squidwards yard. \nIt looks... So ugly bro im ngl. SQUIDWARD SUCKED AT ART. You come across a rusty pipe. \nYou decide to sneak closer to spongebob. But before you can raise your pipe a titan sees you. \nA) throw the pipe \nB) act like a titan",
        "choices": {
            "A": "throw pipe",
            "B": "act like a titan"
        }
    },
        "throw pipe": {
        "text": "You throw the pipe at the titan and it hits him square in the nose. \nThe metal bang echos and the titans rush to eat your flesh. \nRipping you apart as Spongebob smirking does his iconic laugh.",
        "choices": {
        },
        "death_reason": "Honestly I woulda done that too. This game is rigged." 
    },
        "act like a titan": {
        "text": "It's the worst attempt ever yet you pull it off. The titan looks the other way. \nYou raise the pipe and knock spongebob out cold dragging him away from the other titans on guard. \nYou drag Spongebob into his pineapple and murder him. \nYOU WIN! \nGaining 100xp or whatever.",
        "choices": {
        },
        "win_reason": "Huh. I can't believe that actually worked." 
    },
        "guns blazing": {
        "text": "You decide to shoot the revolver at him straight away like a badass! \nOMG WAIT AHHH WHATS HAPPENING A BLACK SPHERE APPEARED. \nTHE TITANS GETTING SUCKED INTO IT. YOU FEEL YOURSELF GETTING SUCKED IN. You're erased from existence...",
        "choices": {
        },
        "death_reason": "Look at the brightside. Atleast you looked badass. Brick woulda approved." 
    },
        "punch teeth in": {
        "text": "DAMN YOUR STRONG. You smash his teeth in making him gag and struggle. You let out your inner demons beating him to a pulp. \nSwinging and swinging. He puts his hands in your eyes blinding you. \nA) break his arms \nB) curve stomp",
        "choices": {
            "A": "break his arms",
            "B": "curve stomp"
        }
    },
        "curve stomp": {
        "text": "When your about to stomp him with your shoe he grabs your leg and throws you into a bolder. \nNow if you were an anime character you woulda lived. \nBut your not so you flat out died.",
        "choices": {},
        "death_reason": "Shoulda been Goku bro cmon"
    },
        "break his arms": {
        "text": "You grab his arms as he screams and snap them off with only your fingers. Gaining your sight back he screams pinned down. A) finish the job B) take pitty",
        "choices": {
            "A": "finish the job",
            "B": "take pitty"
        }
    },
        "finish the job": {
        "text": "You keep beating the sponge until the sounds stop coming. Wow you are a savage. The fish are freed from there slavery and cheer you on. You become the new king. No one crosses you again...",
        "choices": {},
        "win_reason": "Got business done. I can respect that hero."
    },
        "take pitty": {
        "text": "I'm suprised to be honest. Strangely a short jacket wearing skeleton in the distance grins and disappears. Whatever that means. But when you look back spongebob is gone. A note and phone on the ground. It says: I'll skin you alive when I find you. Watch your back.. \nA) Call a friend \nB) Gear up",
        "choices": {
            "A": "Call a friend",
            "B": "gear up"
        }
    },
        "Call a friend": {
        "text": "You call patrick on his phone. He answers whispering to meet him in rock house. \nHe sounds super sick. When you run over he opens the door looking red and pale. \nYou ask him what could you do about spongebob. He hushes you and hurries you inside the rock. \nA) what happened to you \nB) murder him",
        "choices": {
            "A": "what happened to you",
            "B": "murder him"
        }
    },
        "murder him": {
        "text": "You listen to the voices in your head and beat patrick to death. Why would you do such a cruel thing? \nStrangely you feel more powerful. A thrist was unlocked and now you want more! \nA) murder more fish \nB) post this on youtube",
        "choices": {
            "A": "murder more fish",
            "B": "post this on youtube"
        }
    },
        "post this on youtube": {
        "text": "Okay strange choices. \nYou post this on youtube which backfires terribly. \nThe fish see you as a monster which leads to spongebob rallying support to execute you. \nThe fish guard show up 10 minutes later and place you underarrest. \nSpongebob enraged at his best friends death tortures you infront of the fish and makes an example out of you..",
        "choices": {},
        "death_reason": "World's Worst Murderer"
    },
        "murder more fish": {
        "text": "You grab a kitchen knife from patricks home and go around murdering fish gaining power. You slowly feel your body distorting. Once you look in the mirror you realize you look like a monster. Strangely you see that same skeleton. Huh? Maybe you should walk up to him. \nA) bad time \nB) run",
        "choices": {
            "A": "bad time",
            "B": "run"
        }
    },
        "run": {
        "text": "You feel every bone in your body snap and your thrown around with some sort of telekinesis. You had a bad time anyway.",
        "choices": {},
        "death_reason": "Get Dunked On! 🦴"
    },
        "bad time": {
        "text": "The skeleton tells you he thought you were different. He makes fun of you and tries to kill you. \nLuckily you reset each of your 100,000 deaths. Finally landing a hit gaining immense power. \nA) murder more",
        "choices": {
            "A": "murder more"
        }
    },
        "murder more": {
        "text": "You cut down any living thing you see. Fish run and hide. Scream and cry. \nBut you keep killing. You feel unstoppable. Until... No one came. \nYou search and search and find spongebob savaging for food. \nHe sees you and screams. He turns to run and trips on a rock. The horror in his- (step closer):",
        "choices": {
            "A": "step closer"
        }
    },
        "step closer": {
        "text": "You step closer and truly see the fear in his eyes. He tries to fight back and throw a punch. \nBut you grab and snap his arm off. He crawls away but you get closer. \nA) win",
        "choices": {
            "A": "win"
        }
    },
        "win": {
        "text": "You plunge your knife down into him and feed on his essence. \nYou won! But at what cost? \nEveryones dead and your lonely. \nI guess maybe theres more exp on the surface =)",
        "choices": {},
        "win_reason": "You gained lots of LOVE! ❤️"

    },
        "gear up": {
        "text": "You ransack spongebobs house and wow. Its messy. You strangely see an Indian boy in the house named Akhil. \nHe tells you to scram hes busy doing leetcode. Not before taking 40 minutes to get around to opening the door. \nEven though he said it would take 5. How rude. But you do find a cool golden sword and some knights armor. \nYou wear it feeling ready to find that evil sponge. \nA) explore \nB) sit down",
        "choices": {
            "A": "explore",
            "B": "sit down"
        }
    },
        "sit down": {
        "text": "Wait what? You have a serial sponge after you and you decide to sit and chill? \nIs this part of your grand plan? \nA) nah just sittin",
        "choices": {
            "A": "nah just sittin",
        }
    },
        "nah just sittin": {
        "text": "Okay I don't think you realize how serious the situation is? This dude enslaved the whole ocean? He murders for fun? YOU DOUBLE CROSSED HIM! DO SOMETHING! A) Stop ruining my flow bruh",
        "choices": {
            "A": "Stop ruining my flow bruh",
        }
    },
        "Stop ruining my flow bruh": {
        "text": "WHAT DO YOU MEAN? BRO! IM TRYNA SAVE YOUR LIFE! DO SOMETHING DUMBASS! A) go away",
        "choices": {
            "A": "go away"
        }
    },
        "go away": {
        "text": "Fine have it your way. You sink into the couch for so long you turn into dust. \nLeaving the serial sponge to abuse the fish people forever. dick.",
        "choices": {},
        "death_reason": "Just as this happen's you notice something. A paper on the wall with a question and answer. The question (Is Spongebob real?). The answer is a scramb of letter. (ebyam)"
    },
        "explore": {
        "text": "You search the bikini bottom helping fish as you walk around. \nYou see a bunker with some fish guarding it. \nYou investigate and the fish attack with there swords. You pull out your new golden sword earning tons of aura and cut them down with ease. \nEntering inside you find a locked door. \nA) break it down \nB) find the key",
        "choices": {
            "A": "break it down",
            "B": "find the key"
        }
    },
        "break it down": {
        "text": "As you try to smash the door down you hear two gunshots come from inside the room. \nAfter you finally smash it down. \nYou find spongebob and sandy out cold on the floor with the pistol in spongebobs hand. I guess you won?",
        "choices": {},
        "win_reason": "Wait does this remind you of something?"
    },
        "find the key": {
        "text": "You sneak around and find the key. \nOpening the door quickly you hit spongebob in the face pushing him to the ground knocking his head on the stone floor. \nHe's out cold. Sandy runs for her life seemingly forced to be with the sponge. \nYou drag him into the town square where you either kill him with his own sword. Or let the oppressed fish do it. \nA) you \nB) crowd",
        "choices": {
            "A": "you",
            "B": "crowd"
        }
    },
        "you": {
        "text": "Spongebob wakes up in chains with fish surronding him. \nHe screams for help using his famous show as an example on why he should be let free. But the people don't fall for it. \nThey scream KILL HIM! TYRANT! OFF WITH HIS HEAD! Remember Mr Krabs? OFF WITH HIS HEAD! MURDERER. \nWith one swing the sponges head flies to the floor ending his reign of terror.",
        "choices": {},
        "win_reason": "Wait what happened to Mr Krabs?"
    },
        "crowd": {
        "text": "Spongebob wakes up and looks around. The crowd smiling with all types of weapons. \nHe pleads trying to pin the blame on anyone but himself. You whisle as the sea people take revenge. One has a hat from the krusty krab. Neat. \nYou are then awarded a medal of honor. Life feels good!",
        "choices": {},
        "win_reason": "Man of the people."
    },
        "what happened to you": {
        "text": "He explains Spongebob enslaved everyone and now forces Patrick to write sick propaganda with his mayo instrument. \nSpongebob's reputation was in the gutter after the incident. Luckily for him the Bikini Bottom went into a massive depression. \n This made people vurnable to influences. Spongebob used the opportunity to clear his name and gain power. \n He promised to fix everything and lead the Bikini Bottom to greatness. \n He then was elected Mayor and gained the power to make laws. \nHe then slowly tore down safety net laws and made himself king. \nSpongebob was never the same after what happened. He urges you to stop him. \nTake a krabby patty to lure him out. \nThen push him onto one of the fishing hooks that pull fish to the heavens. \nA) yes sir",
        "choices": {
            "A": "yes sir",
        }
    },
        "yes sir": {
        "text": "It's night and you set the krabby trap. Your in the land of hooks where fishermen try to reel in innocent fish. \nHooks lay hovering above the sand. You see a square figure and some fish. \nThe fish turn there back while he moves in. This is your chance.. \nA) push him \nB) snitch",
        "choices": {
            "A": "push him",
            "B": "snitch"
        }
    },
        "snitch": {
        "text": "You walk up and tell spongebob about patricks betrayal. You feel like 6ix9ine. \nYour made wealthy beyond your wildest dreams and have a kushy position in the corrupt government. Patrick screams traitor as hes executed. \nYou are later assassinated by a revolutionary group. \nGuess being a rat didn't work out huh?",
        "choices": {
        },
        "death_reason": "Look on the bright side.......... Nevermind I got nothing."

    },
        "push him": {
        "text": "You push spongebob into the hook and he vanishes into the sky. \nThe fish guards turn in shock. \nLuckily they hated him too and they act like they didn't see anything. \nYou finished your mission and live out your days free with opportunity.",
        "choices": {},
        "win_reason": "Like a true assassin."
    },
        "the truth": {
        "text": "I didn't do it.",
        "choices": {},
    },
}
# The Engine that runs the choose your own adventure

current_scene = "start"

while True:
    scene = scenes[current_scene]
    print("\n" + scene["text"])

    # If no choices → end game
    if not scene["choices"]:
        if "death_reason" in scene: 
            death_screen(scene["death_reason"])
        if "win_reason" in scene:
            win_screen(scene["win_reason"])
        if current_scene == "the truth":
            secret_backstory()
            break

        restart = input("\nPlay again? (Y/N): ").strip().upper()
        if restart == "Y":
            # has a glitch that doesn't display scene text properly FIXED IT!
            current_scene = "start"
            continue
        else:
            print("\nThanks for playing!")
            break

    choice = input("\nChoose from the letters {A,B,C,D,...}: ").strip().upper()

    if choice in scene["choices"]:
        current_scene = scene["choices"][choice]
    else:
        print("Invalid choice. Try again.")

# this is to let the player restart the game without having to stop the code.
"""
    if not scene["choices"]:
        restart = input("\nPlay again? (Y/N): ").strip().upper()
        if restart == "Y":
            current_scene = "start"
        else:
            break


"""





