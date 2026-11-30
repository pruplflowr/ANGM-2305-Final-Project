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
        "text": "The party seems to be in full swing. You encounter a lone\npartygoer and strike up a conversation.",
        "options": ["'What brings you here tonight?'"],
        "next_states": ["intro_1.2"],
        "background": "scene1"
        },
    "intro_1.2": {
        "text": "'I recieved an invitation in the mail not too long ago.\nI haven't a clue who it's from. Do you know who's hosting?'",
        "options": ["'Unfortunately, no. I'm in the same predictament.'"],
        "next_states": ["intro_1.3"],
        "background": "scene1"
        },
    "intro_1.3": {
        "text": "'That's a shame. I think I'll look for the host next, if you\ncare to join me.'",
        "options": ["Go with them.", "Politely decline."],
        "next_states": ["scene1", "intro_1.4"],
        "background": "scene1"
        },
    "intro_1.4": {
        "text": "'I think I'll stay in the main room for now. I hope to see you around, though.'",
        "options": ["Continue."],
        "next_states": ["scene3"],
        "background": "scene1"
        },
    "intro_2": {
        "text": "You head over to the refreshments table to get a drink and a small\nplate of food. From there, you watch the rest of the party unfold.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene2", "scene2"],
        "background": "scene1"
        },
    "scene2": {
        "text": "From here, you notice a lone partygoer leave the room. You're\nunsure where they're going, but you decide to stay here.",
        "options": ["Continue.", "Continue."],
        "next_states": ["scene3", "scene3"],
        "background": "scene1"
        },
}

backgrounds = {
    "scene1": Scene("test_background1.jpg"),
    "scene2": Scene("test_background2.jpg")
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