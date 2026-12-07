# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================

from text import (
    MAIN_SCREEN,
    VALID_MAIN_CHOICES,
    MAIN_REPEAT_MESSAGE
)

from game_utils import Player


def display_stats(player: Player):
    """
    Display the player's current statistics and inventory.

    The function should display:
    - current gold
    - current health
    - minimum damage
    - maximum damage

    If at least one item is owned, display an INVENTORY heading
    followed by only the items whose ownership flags are True.
    If no items are owned, do not display the INVENTORY heading.
    Displaying information must not change any player attributes.

    The inventory should display each item the player currently owns:
    - Weighted Rock
    - Paper Armor
    - Sharpened Scissors
    - Crown of the Three Hands

    After displaying the player's information, pause until the
    player presses Enter.

    Args:
        player: The Player object representing the current player.
    """

    # Display the player's current stats.
    # HINT: Look at the attributes available in the Player class.
    print(f"Money:      {player.money}")
    print(f"Health:     {player.health}")
    print(f"Min Damage: {player.min_damage}")
    print(f"Max Damage: {player.max_damage}")
    if player.pet is not None:
        print(f"Pet:        {player.pet.name}")
        print(f"Pet Health: {player.pet.health}/{player.pet.max_health}")
        print(f"Pet Damage: {player.pet.min_damage}-{player.pet.max_damage}")

    # Only display INVENTORY if the player owns at least one item.
    #
    # HINT:
    # Use "or" to check the player's item attributes.
    if (player.has_crown or player.has_paper_armor or player.has_sharpened_scissors or player.has_weighted_rock or player.pet is not None):
        print("\nINVENTORY:")

        # Check each item separately.
        # If the player owns it, display its name.

        if player.has_weighted_rock:
            print("- Weighted Rock")

            #ASCIII for rock
            if player.has_weighted_rock:

             print(r"""
                                    _____
                                 _/      \__
                                /  \  .      \
                               |    \    .    |
                               |  .   \       |
                                \      \  .  /
                                 \__________/
                             """)   
        

        if player.has_paper_armor:
            print("- Paper Armor")

            # ASCIII for paper
            if player.has_paper_armor:
                
                print(r"""
                          _______________
                         |               |
                         |  __________   |
                         |  __________   |
                         |  __________   |
                         |  ______       |
                         |               |
                         |_______________|
                     """)

        if player.has_sharpened_scissors:
            print("- Sharpened Scissors")

            # ASCIII for scissors
            if player.has_sharpened_scissors:

                print(r"""
                                         \           /
                                          \         /
                                           \       /
                                            \     /
                                             \   /
                                              \ /
                                               X
                                              / \
                                             /   \
                                            /     \
                                           /       \
                                         /   \     /  \
                                        |     |   |    |
                                         \___/     \___/
                                        """)

        if player.has_crown:
            print("- Crown of the Three Hands")

        if player.pet is not None:
            print(f"- {player.pet.name}")

            # ASCIII for puppy
            if player.pet.name == "Puppy":
                puppy = r"""
                                  / \     / \
                                 (   \___/   )
                                 (  ●     ●  )
                                 (     ᴥ     )
                                  (  \___/  )
                """
                print(puppy)
            
            
             #ASCIII for kitten
            elif player.pet.name == "Kitten":
                pet = r"""
                                        /\_/\
                                        ( o.o )
                                         > ^ <
                """
                print(pet)

            if player.pet.has_treat:
                print("  - Pet Treat (grown up)")

            #ASCIII for prt treat
            treat = r"""
                                  @@@@@  @@@@@  @@@@@    @    @@@@@
                                    @    @   @  @       @ @     @
                                    @    @@@@@  @@@@@  @   @    @
                                    @    @  @   @      @@@@@    @
                                    @    @   @  @@@@@  @   @    @
                                 """
            print(treat)   

            if player.pet.has_shiny_collar:
                print("  - Shiny Collar")

                #ASCIII for collar
                collar = r"""
                                         ✧  ♦️  ✧  ♦️  ✧
                                        /================\
                                        \________________/
                                    """
                print(collar)


            if player.pet.has_pet_armor:
                print("  - Pet Armor")

                 #ASCIII for pet armor
                pet_armor = r"""
                                               __________                                                      
                                              /  _______  \
                                             /  /       \  \
                                             |  |  ___  |  |
                                             |  | |___| |  |
                                             |  |_______|  |
                                              \    ___    /
                                               \_________/
                                               /  /   \  \
                                              /__/     \__\
                                    """
                print(pet_armor)



            if player.pet.has_pet_glasses:
                print("  - Cool Pet Glasses")

                #ASCIII for prt glasses
                pet_glasses = r"""
                                                  .-----.   .-----.
                                                 (       )-(       )
                                                  '-----'   '-----'
                            """
                print(pet_glasses)



    # Pause before returning to the town menu.
    input("\nPress Enter to continue...")


def chose_what_to_do(player: Player) -> str:
    """
    Display the main town menu and ask the player what they want to do.

    The function should:
    1. Display the player's current statistics and inventory using
       display_stats().
    2. Display the main menu.
    3. Include the player's name in the main menu message.
    4. Ask the player to choose an action.
    5. Validate the player's choice.
    6. Continue asking until a valid choice is entered.
    7. Return the valid choice.

    Args:
        player: The Player object representing the current player.

    Returns:
        The validated choice as a string:
        - "1" for shopping
        - "2" for fighting
        - "3" for resting
        - "exit" for quitting
    """

    # First, display the player's stats and inventory.
    display_stats(player)

    # MAIN_SCREEN contains the placeholder:
    # ~PLAYERNAME~
    #
    # Replace it with the player's actual name.
    #
    # HINT:
    # my_string.replace("old text", "new text")
    main_message = MAIN_SCREEN.replace("~PLAYERNAME~", player.name)

    # Access to Final Boss 
    has_beast_access = (
    player.has_weighted_rock
    and player.has_paper_armor
    and player.has_sharpened_scissors
    )

    if has_beast_access:
        if has_beast_access:
            main_message += (
        "\n"
        "=====================================\n"
        " SECRET QUEST UNLOCKED\n"
        "=====================================\n"
        "The legendary Three-Handed Beast\n"
        "awaits a worthy challenger.\n\n"
        'Enter "4" to hunt the Beast.\n'
        "=====================================\n"
    )

    # Display the menu and get the player's choice.
    game_state = input(main_message)

    # Validate the player's choice.
    valid_choices = VALID_MAIN_CHOICES.copy()

    if has_beast_access:
        valid_choices.append("4")

    while game_state not in valid_choices:
        game_state = input(MAIN_REPEAT_MESSAGE)

    # Return the validated choice to game.py.
    return game_state