import pygame
import sys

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
        "background": "scene1"
        },
    "intro": {
        "text": "Welcome to Alderhall Manor. You recieved an anonymous\ninvitation to attend a party here. What will you do first?",
        "options": ["Interact with the other guests.", "Grab a bite to eat."],
        "next_states": ["intro_1", "intro_2"],
        "background": "scene1"
    },
    "intro_1": {
        "text": "The party seems to be in full swing. You encounter a lone\npartygoer and strike up a conversation. He seems friendly.",
        "options": ["Stay a while longer.", "Politely excuse yourself."],
        "next_states": ["intro_1.1", "intro_1.2"],
        "background": "scene1"
        },
    "intro_1.1": {
        "text": "You learn that he also does not why he recieved an invitation.\nHe'll be looking for the host, to hopefully find out more.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_1", "scene_1"],
        "background": "scene1"
        },
    "intro_1.2": {
        "text": "You excuse yourself from the conversation and go converse with\nother guests. You see him leave the room out of the corner of your eye.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_1", "scene_1"],
        "background": "scene1"
        },
    "intro_2": {
        "text": "You head to the refreshments table to get something to eat.\nOut of the corner of your eye, you see one of the guests exit the room.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_1", "scene_1"],
        "background": "scene1"
        },
    "scene_1": {
        "text": "The party continues, and you watch from the distance. You watch\na couple dancing with one another, looking quite intoxicated.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_1.1", "scene_1.1"],
        "background": "scene1"
        },
    "scene_1.1": {
        "text": "You watch as the woman breaks away from the dance, laughing easily.\nShe excuses herself from the party and heads to another room.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_2", "scene_2"],
        "background": "scene1"
        },
    "scene_2": {
        "text": "Not long after, a scream rings out from the second floor.",
        "options": ["Go see what's wrong.", "Hang back. It might be dangerous."],
        "next_states": ["scene_2.1", "scene_2.4"],
        "background": "scene1"
        },
    "scene_2.1": {
        "text": "You follow the sudden crowd rushing to see what caused the\ncommotion. You find the intoxicated woman looking distressed.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_2.2", "scene_2.2"],
        "background": "scene1"
        },
    "scene_2.2": {
        "text": "She tells everyone in a shaky voice that she's found a body in\none of the bedrooms. A panicked whisper ripples through the crowd.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_2.3", "scene_2.3"],
        "background": "scene1"
        },
    "scene_2.2": {
        "text": "She tells everyone in a shaky voice that she's found a dead body in\none of the bedrooms. A panicked whisper ripples through the crowd.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_2.3", "scene_2.3"],
        "background": "scene1"
        },
    "scene_2.3": {
        "text": "Suddenly, the man you conversed with earlier shows up. He\ntells everyone not to worry, and that he will call the authorities.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_3", "scene_3"],
        "background": "scene1"
        },
    "scene_2.4": {
        "text": "You stay in the main hall as a majority of the crowd\nfiles out of the room. It's suddenly much more quiet.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_2.5", "scene_2.5"],
        "background": "scene1"
        },
    "scene_2.5": {
        "text": "It's only you and a few others left in the room, now. You hear the\ndistant chatter of those who went to see the commotion.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene_2.6", "scene_2.6"],
        "background": "scene1"
        },
    "scene_2.6": {
        "text": "Suddenly, the overhead lights go out, and you are plunged\ninto darkness. Then, footsteps rapidly approach--",
        "options": ["You should--", "--get out of here"],
        "next_states": ["ending_1", "ending_1"],
        "background": "scene1"
        },
    "ending_1": {
        "text": "But it is too late. You have reached an ending.\nENDING 1: LEFT BEHIND",
        "options": ["Try Again?", "Try Again?"],
        "next_states": ["intro", "intro"],
        "background": "scene1"
        },
}

backgrounds = {
    "scene1": Scene("test_background1.jpg"),
    "scene2": Scene("test_background2.jpg")
}
# BACKGROUNDS TO ADD: Main hall, hallway, blank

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
        print(f"Player chose option {choice + 1}: {state_info['options'][choice]}")
        return(next_state, background)
    else:
        print("No further choices available.")
        return current_state

def main():
    running = True
    selected_index = 0
    current_state = "start"
    background = backgrounds["scene1"]
    
    while running:
        for event in pygame.event.get():
            options = story_states[current_state]["options"]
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