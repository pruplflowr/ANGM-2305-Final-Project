# A Night at Alderhall Manor

## Demo
Demo Video: <https://youtu.be/OTn1NKFVXV0>

## GitHub Repository
GitHub Repo: <https://github.com/pruplflowr/ANGM-2305-Final-Project>

## Description
A Night at Alderhall Manor is a short visual novel with branching choices. It contains 4 endings in total, and the story will adapt depending on what choice the user has picked. The story is presented in a simple text format but has accompanying backgrounds that change depending on where the player currently is in the story. Choices are limited to 2 options. The player can press the left arrow key or right arrow key to select a choice, then press enter to lock in that decision and progress the story.

The game's story and choices are stored in a dictionary (story_states) that the code will read from and update accordingly. The background displayed under each story line is also stored in this dictionary, with a separate dictionary (backgrounds) used to tie the names used to the proper files.

If I had more time to work on this project, I would ensure there was some visual feedback to selecting a choice. Currently, there is no way to know what choice has been selected unless you progress the story and see the corresponding outcome. I would also implement proper animations for scrolling text and fades between background changes, as I believe that these are staples of a visual novel.