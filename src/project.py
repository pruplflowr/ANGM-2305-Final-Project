import pygame

pygame.init()
pygame.font.init()
pygame.display.set_caption("A Night in Alderhall Manor")
clock = pygame.time.Clock()
resolution = (800, 600) 
screen = pygame.display.set_mode(resolution)

class Scene:
    def __init__(self, background_path):
        self.background = pygame.image.load(background_path)

    def draw(self, screen):
        screen.blit(self.background, (0, 0))

story_states = {
    "start": {
        "text": "Welcome to the game. Press LEFT or RIGHT to choose an option.\nThen, press ENTER to continue.",
        "options": ["Continue.", "Continue."],
        "next_states": ["intro", "intro"],
        "background": "blank"
        },
    "intro": {
        "text": "Welcome to Alderhall Manor. You recieved an anonymous\ninvitation to attend a party here. What will you do first?",
        "options": ["Interact with the other guests.", "Grab a bite to eat."],
        "next_states": ["intro_1", "intro_2"],
        "background": "mainhall"
    },
    "intro_1": {
        "text": "The party seems to be in full swing. You encounter a lone\npartygoer and strike up a conversation. He seems friendly.",
        "options": ["Stay a while longer.", "Politely excuse yourself."],
        "next_states": ["intro_1.1", "intro_1.2"],
        "background": "mainhall"
        },
    "intro_1.1": {
        "text": "You learn that he also does not why he recieved an invitation.\nHe'll be looking for the host, to hopefully find out more.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_1", "scene_1"],
        "background": "mainhall"
        },
    "intro_1.2": {
        "text": "You excuse yourself from the conversation and go converse with\nother guests. You see him leave the room out of the corner of your eye.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_1", "scene_1"],
        "background": "mainhall"
        },
    "intro_2": {
        "text": "You head to the refreshments table to get something to eat.\nOut of the corner of your eye, you see one of the guests exit the room.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_1", "scene_1"],
        "background": "mainhall"
        },
    "scene_1": {
        "text": "The party continues, and you watch from the distance. You watch\na couple dancing with one another, looking quite intoxicated.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_1.1", "scene_1.1"],
        "background": "mainhall"
        },
    "scene_1.1": {
        "text": "You watch as the woman breaks away from the dance, laughing easily.\nShe excuses herself from the party and heads to another room.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_2", "scene_2"],
        "background": "mainhall"
        },
    "scene_2": {
        "text": "Not long after, a scream rings out from the second floor.",
        "options": ["Go see what's wrong.", "Hang back. It might be dangerous."],
        "next_states": ["scene_2.1", "scene_2.4"],
        "background": "mainhall"
        },
    "scene_2.1": {
        "text": "You follow the sudden crowd rushing to see what caused the\ncommotion. You find the intoxicated woman looking distressed.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_2.2", "scene_2.2"],
        "background": "hallway1"
        },
    "scene_2.2": {
        "text": "She tells everyone in a shaky voice that she's found a dead body in\none of the bedrooms. A panicked whisper ripples through the crowd.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_2.3", "scene_2.3"],
        "background": "hallway1"
        },
    "scene_2.3": {
        "text": "Suddenly, the man you conversed with earlier shows up. He\ntells everyone not to worry, and that he will call the authorities.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_3", "scene_3"],
        "background": "hallway1"
        },
    "scene_2.4": {
        "text": "You stay in the main hall as a majority of the crowd\nfiles out of the room. It's suddenly much more quiet.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_2.5", "scene_2.5"],
        "background": "mainhall"
        },
    "scene_2.5": {
        "text": "It's only you and a few others left in the room, now. You hear the\ndistant chatter of those who went to see the commotion.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_2.6", "scene_2.6"],
        "background": "mainhall"
        },
    "scene_2.6": {
        "text": "Suddenly, the overhead lights go out, and you are plunged\ninto darkness. Then, footsteps rapidly approach--",
        "options": ["You should--", "--get out of here"],
        "next_states": ["ending_1", "ending_1"],
        "background": "mainhall_var"
        },
    "ending_1": {
        "text": "But it is too late. You have reached an ending.\nENDING 1: LEFT BEHIND",
        "options": ["Try Again?", "Try Again?"],
        "next_states": ["intro", "intro"],
        "background": "blank"
        },
    "scene_3": {
        "text": "The manor is abuzz as everyone grapples with this new information.\nYou all watch the mysterious man as he talks on the phone.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_3.1", "scene_3.1"],
        "background": "mainhall"
        },
    "scene_3.1": {
        "text": "After some waiting, he hangs up. 'They can't get here in this\nweather', he says. You're on your own. What do you do?",
        "options": ["Talk to the mysterious man.", "Talk to the woman who found the body."],
        "next_states": ["scene_3.2", "scene_3.6"],
        "background": "mainhall"
        },
    "scene_3.2": {
        "text": "You approach the mysterious man and ask what he's learned.\nHe tells you he recognizes the body--it's the manor's owner.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_3.3", "scene_3.3"],
        "background": "mainhall"
        },
    "scene_3.3": {
        "text": "Something about him feels...off. He's oddly calm about the\nentire situation. You ask him if you can talk, one-on-one.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_3.4", "scene_3.4"],
        "background": "mainhall"
        },
    "scene_3.4": {
        "text": "He agrees, and you two head to a separate room. Suddenly, the\nair feels colder. You turn to him, and he looks just as confused.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_3.5", "scene_3.5"],
        "background": "hallway2"
        },
    "scene_3.5": {
        "text": "Before you can even get a word out, a sense of dread overtakes you.",
        "options": ["Are you sure...", "...you have the right person?"],
        "next_states": ["ending_2", "ending_2"],
        "background": "hallway2_var"
        },
    "ending_2": {
        "text": "But it is too late. You have reached an ending.\nENDING 2: RED HERRING",
        "options": ["Try again?", "Try again?"],
        "next_states": ["intro", "intro"],
        "background": "blank"
        },
    "scene_3.6": {
        "text": "You approach the woman who found the dead body. She still\nlooks shaken, and she turns to you warily.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_3.7", "scene_3.7"],
        "background": "mainhall"
        },
    "scene_3.7": {
        "text": "You ask her if she's alright. She shakes her head vigorously--she\ndoesn't want to talk.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_3.8", "scene_3.8"],
        "background": "mainhall"
        },
    "scene_3.8": {
        "text": "She leaves the room, muttering something about privacy. You turn\nto the other guests, who seem to be idling around nervously.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_3.9", "scene_3.9"],
        "background": "mainhall"
        },
    "scene_3.9": {
        "text": "Not two minutes later, a sense of something gone amiss washes over\nyou. You feel like something has happened to the woman.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_4", "scene_4"],
        "background": "mainhall"
        },
    "scene_4": {
        "text": "Praying you may be wrong, you hurriedly follow in her footsteps.\nUpon hearing the commotion, a few others join you.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_4.1", "scene_4.1"],
        "background": "hallway2"
        },
    "scene_4.1": {
        "text": "You've barely turned two corners before you see her body, lying still\n on the floor.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_4.2", "scene_4.2"],
        "background": "hallway2"
        },
    "scene_4.2": {
        "text": "'...Aren't you the last one who spoke to her?', one of the people who\naccompanied you asks, a tint of suspicion in their voice.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_4.3", "scene_4.3"],
        "background": "hallway2"
        },
    "scene_4.3": {
        "text": "Before you can defend yourself, another person runs off back to the\nmain hall. When you return, everyone regards you with trepidation.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_4.4", "scene_4.4"],
        "background": "hallway2"
        },
    "scene_4.4": {
        "text": "You sit alone to the side for a while. Eventually, a man approaches\nyou. 'I don't think you did it,' he says.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_4.5", "scene_4.5"],
        "background": "mainhall"
        },
    "scene_4.5": {
        "text": "You thank him, though he can't possibly know for sure. The two of you\nwatch as another person exits the room to look around.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_4.6", "scene_4.6"],
        "background": "mainhall"
        },
    "scene_4.6": {
        "text": "After another 10 minutes have passed, a group of three decides to\ncheck on the person who left. They return, looking shaken.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_5", "scene_5"],
        "background": "mainhall"
        },
    "scene_5": {
        "text": "Another body has been found. It is the man who just left the room.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_5.1", "scene_5.1"],
        "background": "mainhall"
        },
    "scene_5.1": {
        "text": "As the room falls into another nervous frenzy, a thought strikes you...\nWhat do all of the people who have died have in common?",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_5.2", "scene_5.2"],
        "background": "mainhall"
        },
    "scene_5.2": {
        "text": "...Has there been anyone else with them when they left the crowd?\nYou decide to test your theory...but who to ask?",
        "options": ["Approach the man who phoned the authorities.", "Approach the man who believes you aren't the culprit."],
        "next_states": ["scene_5.3", "scene_5.6"],
        "background": "mainhall"
        },
    "scene_5.3": {
        "text": "When you tell him your theory, he seems to believe you and agrees\nto join you. Together, you leave the main hall.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_5.4", "scene_5.6"],
        "background": "mainhall"
        },
    "scene_5.4": {
        "text": "There is a tense air as the two of you walk down the halls. Neither\nof you speak as you venture further into the manor.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_5.5", "scene_5.5"],
        "background": "hallway1"
        },
    "scene_5.5": {
        "text": "You walk around for a few minutes, exploring the other rooms.\nAfter some exploring, you return to the main hall.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_6", "scene_6"],
        "background": "hallway1"
        },
    "scene_5.6": {
        "text": "When you tell him your theory, he seems to believe you and agrees\nto join you. Together, you leave the main hall.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_5.7", "scene_5.7"],
        "background": "hallway1"
        },
    "scene_5.7": {
        "text": "There is a tense air as the two of you walk down the halls. Neither\nof you speak as you venture further into the manor.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_5.8", "scene_5.8"],
        "background": "hallway1"
        },
    "scene_5.8": {
        "text": "You turn the corner, and suddenly, a feeling of dread washes over you.\nYou stop in your tracks, and turn to look behind you.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_5.9", "scene_5.9"],
        "background": "hallway1_var"
        },
    "scene_5.9": {
        "text": "Your partner is gone.",
        "options": ["You've been--", "--left alone"],
        "next_states": ["ending_3", "ending_3"],
        "background": "hallway1_var"
        },
    "ending_3": {
        "text": "But it is too late. You have reached an ending.\nENDING 3: BETRAYAL",
        "options": ["Try again?", "Try again?"],
        "next_states": ["intro", "intro"],
        "background": "blank"
        },
    "scene_6": {
        "text": "You may be onto something. Even if your theory is wrong, it doesn't\nhurt to tell the others. You go around and share information.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_6.1", "scene_6.1"],
        "background": "mainhall"
        },
    "scene_6.1": {
        "text": "Some believe you. Others don't. Most simply choose to err on\nthe side of caution, and heed your warning.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_6.2", "scene_6.2"],
        "background": "mainhall"
        },
    "scene_6.2": {
        "text": "But, as the night continues on, and the rain continues to pound\nat the windows, the crowds slowly dwindle.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_6.3", "scene_6.3"],
        "background": "mainhall_var"
        },
    "scene_6.3": {
        "text": "Some try to leave the manor themselves. Others mean well, and\nleave to find rations for. Whatever the case, they don't return.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_6.4", "scene_6.4"],
        "background": "mainhall_var"
        },
    "scene_6.4": {
        "text": "And soon, the manor has fallen silent.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_7", "scene_7"],
        "background": "mainhall_var"
        },
    "scene_7": {
        "text": "What's happening? Surely they see the pattern--with every\nnew disappearance, your theory only cements itself further.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_7.1", "scene_7.1"],
        "background": "mainhall_var"
        },
    "scene_7.1": {
        "text": "You recognize a few faces and are silently grateful that\nsome people see sense. You only have to wait out the night.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_7.2", "scene_7.2"],
        "background": "mainhall_var"
        },
    "scene_7.2": {
        "text": "But as you watch, the man who phoned the authorities gets up\nand begins to leave the room.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_7.3", "scene_7.3"],
        "background": "mainhall_var"
        },
    "scene_7.3": {
        "text": "You immediately get up to try and stop him but are stopped\nby the man you spoke with earlier. He smiles at you.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_7.4", "scene_7.4"],
        "background": "mainhall_var"
        },
    "scene_7.4": {
        "text": "'He says he heard the phone ringing,' he tells you.\nYou look at him in confusion--you don't hear anything.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_7.5", "scene_7.5"],
        "background": "mainhall_var"
        },
    "scene_7.5": {
        "text": "You hope in vain that the man returns, but after much time\nhas passed, you know he's gone, too.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_7.6", "scene_7.6"],
        "background": "mainhall_var"
        },
    "scene_7.6": {
        "text": "You don't understand what's happening. The man watches you,\nstill smiling.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_7.7", "scene_7.7"],
        "background": "mainhall_var"
        },
    "scene_7.7": {
        "text": "Suddenly, an urge over takes you--what if the man is still alive?",
        "options": ["You should go check on him.", "You should go check on him."],
        "next_states": ["scene_7.8", "scene_7.8"],
        "background": "mainhall_var"
        },
    "scene_7.8": {
        "text": "As you get up, the man asks you where you are going,\nhis tone airy. You don't respond.",
        "options": ["Leave the room.", "Leave the room."],
        "next_states": ["scene_7.9", "scene_7.9"],
        "background": "mainhall_var"
        },
    "scene_7.9": {
        "text": "It is silent, further in the manor. You can barely hear\nthe rain outside. You continue to walk.",
        "options": ["What exactly are you looking for?", "Why did you leave the main hall?"],
        "next_states": ["scene_7.10", "scene_7.10"],
        "background": "hallway1_var"
        },
    "scene_7.10": {
        "text": "As the thought strikes you, you realize where you are.\nPanic overtakes you--there's no one around.",
        "options": ["Why exactly--", "--did you leave everyone?"],
        "next_states": ["ending_4", "ending_4"],
        "background": "hallway1_var"
        },
    "ending_4": {
        "text": "But it is too late. You have reached the ending.\nENDING 4: INEVITABLE",
        "options": ["Go back to the beginning.", "Go back to the beginning."],
        "next_states": ["intro", "intro"],
        "background": "blank"
        }
}

backgrounds = {
    "blank": Scene("blankbg.png"),
    "mainhall": Scene("mainhall.png"),
    "mainhall_var": Scene("mainhall_variation.png"),
    "hallway1": Scene("hallway1.png"),
    "hallway1_var": Scene("hallway1_variation.png"),
    "hallway2": Scene("hallway2.png"),
    "hallway2_var": Scene("hallway2_variation.png")
}

def display_story(state):
    font = pygame.font.SysFont('Cambria Math', 24)
    text = font.render(story_states[state]["text"], True, 'White')
    screen.blit(text, (50, 50))

    options = story_states[state]["options"]
    y_offset = 150
    for i, option in enumerate(options):
        option_text = font.render(option, True, 'White')
        screen.blit(option_text, (50, y_offset + i * 50))

    pygame.display.flip()

def update_story(choice, story_states, current_state):
    state_info = story_states[current_state]
    if state_info["options"]:
        next_state = state_info["next_states"][choice]
        background = backgrounds[state_info["background"]]
        return(next_state, background)
    else:
        return current_state

def main():
    running = True
    selected_index = 0
    current_state = "start"
    background = backgrounds["blank"]
    
    while running:
        for event in pygame.event.get():
            next_states = story_states[current_state]["next_states"]
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    selected_index = 0
                elif event.key == pygame.K_RIGHT:
                    selected_index = 1
                elif event.key == pygame.K_RETURN:
                    current_state = next_states[selected_index]
                    new_background = update_story(selected_index, story_states, current_state)
                    background = new_background[1]
        background.draw(screen)
        display_story(current_state)
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()