# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================

from game_utils import Player, Pet
from text import (
    STORE_MESSAGE,
    VALID_STORE_CHOICES,
    STORE_REPEAT_MESSAGE,
)
from constants import (
    ROCK_PRICE,
    ROCK_MIN_DAMAGE_BONUS,
    PAPER_PRICE,
    PAPER_MAX_HEALTH_BONUS,
    SCISSORS_PRICE,
    SCISSORS_MAX_DAMAGE_BONUS,
    CROWN_PRICE,
    PET_PRICE,
    PET_TREAT_PRICE,
    SHINY_COLLAR_PRICE,
    PET_ARMOR_PRICE,
    PET_GLASSES_PRICE,
)



def shop(player: Player):
    """
    Allow the player to visit the store and purchase items.

    The function should:
    1. Display the store menu and ask what the player wants to buy.
    2. Continue asking until a valid choice is entered.
       Invalid choices must not change the player's gold,
       inventory, health, or damage.
    3. Process the selected purchase or leave action.
    4. Repeat the menu until the player leaves or purchases the crown.

    The store contains the following items:

    Choice "1": Weighted Rock
        - Costs ROCK_PRICE gold.
        - Can only be purchased once.
        - Set player.has_weighted_rock to True.
        - Increase minimum damage by ROCK_MIN_DAMAGE_BONUS.

    Choice "2": Paper Armor
        - Costs PAPER_PRICE gold.
        - Can only be purchased once.
        - Set player.has_paper_armor to True.
        - Increase maximum health by PAPER_MAX_HEALTH_BONUS.
        - Leave current health unchanged.

    Choice "3": Sharpened Scissors
        - Costs SCISSORS_PRICE gold.
        - Can only be purchased once.
        - Set player.has_sharpened_scissors to True.
        - Increase maximum damage by SCISSORS_MAX_DAMAGE_BONUS.

    Choice "4": Crown of the Three Hands
        - Costs CROWN_PRICE gold.
        - Can only be purchased once.
        - Set player.has_crown to True.
        - Immediately leave the store after a successful purchase.
          The main game handles displaying the win message.

    For each purchase attempt:
        - Check whether the player already owns the item first.
        - If already owned, display an appropriate message.
        - Otherwise, check whether the player has at least the price.
          A player with exactly the required gold can buy the item.
        - If affordable, subtract the price exactly once and apply
          the item's ownership flag and bonus, when applicable.
        - Display a message confirming a successful purchase.
        - If unaffordable, display an insufficient-gold message.
        - Rejected purchases must leave all player attributes unchanged.

    Choice "5": Leave
        - Display a departure message.
        - Leave all player attributes unchanged.
        - Exit the store and return to the main game.

    Pause for Enter after each purchase attempt while the player
    remains in the store, including unsuccessful attempts.
    Do not pause when leaving or successfully purchasing the crown.

    Args:
        player: The Player object representing the current player.
    """

    # ASCII for store
    print(r"""
                 _____________________
                /______________________\
               /________________________\
              |          STORE           |
       _______|__________________________|______
      |  []  []  []  []  []  []  []  []  []  [] |
      |=========================================|
      |    /  /  /  /  /  /  /  /  /  /  /  /   |
      |___/__/__/__/__/__/__/__/__/__/__/__/____|
      |                                         |
      |   _____________       _____________     |
      |  |             |     |             |    |
      |  |   .-----.   |     |   .-----.   |    |
      |  |   |     |   |     |   |     |   |    |
      |  |   |     |   |     |   |     |   |    |
      |  |___|_____|___|     |___|_____|___|    |
      |                                         |
      |       __________                        |
      |      |          |                       |
      |      |          |                       |
      |      | o        |                       |
      |      |          |                       |
      |______|__________|_______________________|
      
    """)


    # Keep displaying the store until the player chooses to leave
    # or purchases the crown.
    still_shopping = True

    while still_shopping:

        # Ask the player what they would like to buy.
        player_store_choice = input(STORE_MESSAGE)

        # Validate the player's choice.
        while player_store_choice not in VALID_STORE_CHOICES:
            player_store_choice = input(STORE_REPEAT_MESSAGE)

        # ----------------------------------------------------
        # CHOICE 1: WEIGHTED ROCK
        # ----------------------------------------------------
        if player_store_choice == "1":

            # First, check whether the player already owns it.
            if player.has_weighted_rock:
                print("You already own a Weighted Rock!")

            # Otherwise, check whether the player can afford it.
            elif player.money >= ROCK_PRICE:

                # Subtract the price from the player's money.
                # HINT: Look at the Player methods in game_utils.py.
                player.pay_gold(ROCK_PRICE)

                # Mark the item as owned.
                player.has_weighted_rock = True

                # Apply the minimum-damage bonus.
                # HINT: Look at the Player methods in game_utils.py.
                player.update_min_dmg(ROCK_MIN_DAMAGE_BONUS)

                print("You bought a Weighted Rock!")
                print(
                    f"Your minimum damage has increased to "
                    f"{player.min_damage}."
                )

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 2: PAPER ARMOR
        # ----------------------------------------------------
        elif player_store_choice == "2":

            if player.has_paper_armor:
                print("You already own Paper Armor!")

            elif player.money >= PAPER_PRICE:

                # Pay for the item.
                player.pay_gold(PAPER_PRICE)

                # Mark the item as owned.
                player.has_paper_armor = True

                # Apply the maximum-health bonus.
                player.update_max_health(PAPER_MAX_HEALTH_BONUS)

                print("You bought Paper Armor!")
                print(
                    f"Your max health has increased to "
                    f"{player.max_health}."
                )

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 3: SHARPENED SCISSORS
        # ----------------------------------------------------
        elif player_store_choice == "3":

            if player.has_sharpened_scissors:
                print("You already own Sharpened Scissors!")

            elif player.money >= SCISSORS_PRICE:

                # Pay for the item.
                player.pay_gold(SCISSORS_PRICE)

                # Mark the item as owned.
                player.has_sharpened_scissors = True
                # Apply the maximum-damage bonus.
                player.update_max_dmg(SCISSORS_MAX_DAMAGE_BONUS)

                print("You bought Sharpened Scissors!")
                print(
                    f"Your maximum damage has increased to "
                    f"{player.max_damage}."
                )

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 4: CROWN OF THE THREE HANDS
        # ----------------------------------------------------
        elif player_store_choice == "4":

            # Check whether the player already owns the crown.
            if player.has_crown:
                print("You already have the Crown of the Three Hands!")

            # Otherwise, check whether the player can afford it.
            elif player.money >= CROWN_PRICE:

                # Pay for the crown.
                player.pay_gold(CROWN_PRICE)

                # The crown is the game's win condition.
                player.has_crown = True

                # ASCIII for crown
                print(r"""
              /\       /\       /\
             /  \     /  \     /  \
            /    \   /    \   /    \
           /      \/        \/      \
          /                          \
         /___________________________\
         |     .      .      .       |
         |    / \    / \    / \      |
         |   /___\  /___\  /___\     |
         |___________________________|
          \                         /
           \_______________________/
                """)           

                print("You bought the Crown of the Three Hands!")
                print(
                    "You now possess the legendary prize of "
                    "Rock, Paper, Scissors!"
                )

                # Leave the store immediately after purchasing it.
                # We do this because it is the win condition of our game.
                still_shopping = False

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 6: BUY A PUPPY OR KITTEN
        # ----------------------------------------------------
        elif player_store_choice == "6":
            if player.pet is not None:
                print("You already have a pet!")
            elif player.money >= PET_PRICE:
                pet_choice = input("Would you like a puppy or a kitten? Enter 1 for puppy or 2 for kitten: ")
                while pet_choice not in ("1", "2"):
                    pet_choice = input("Please enter 1 for puppy or 2 for kitten: ")
                pet_name = "Puppy" if pet_choice == "1" else "Kitten"
                # Pet stats are set below the player's starting stats.
                pet_health = max(1, player.max_health // 2)
                pet_min_damage = max(0, player.min_damage - 1)
                pet_max_damage = max(pet_min_damage, player.max_damage // 2)
                player.pay_gold(PET_PRICE)
                player.pet = Pet(pet_name, pet_health, pet_min_damage, pet_max_damage)
                print("You now have a cute companion to explore and fight!")

                # ASCIII for puppy
                if pet_choice == "1":
                    puppy = r"""
                                     / \     / \
                                    (   \___/   )
                                    (  ●     ●  )
                                    (     ᴥ     )
                                     (  \___/  )
                 """
                    print(puppy)


                #ASCIII for kitten
                elif pet_choice == "2":
                    pet = r"""
                                        /\_/\
                                       ( o.o )
                                        > ^ <
                """
                    print(pet)


            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 7: PET TREAT
        # ----------------------------------------------------
        elif player_store_choice == "7":
            if player.pet is None:
                print("You need to purchase a pet first.")
            elif player.pet.has_treat:
                print("You already bought a treat for your pet!")
            elif player.money >= PET_TREAT_PRICE:
                player.pay_gold(PET_TREAT_PRICE)
                player.pet.has_treat = True
                player.pet.grown_up = True
                player.pet.min_damage += 2
                player.pet.max_damage += 2
                print("Your pet is now grown up and has a higher attack damage.")

                #ASCIII for prt treat
                treat = r"""
                                   @@@@@  @@@@@  @@@@@    @    @@@@@
                                     @    @   @  @       @ @     @
                                     @    @@@@@  @@@@@  @   @    @
                                     @    @  @   @      @@@@@    @
                                     @    @   @  @@@@@  @   @    @
                    """
                print(treat)

            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 8: SHINY COLLAR
        # ----------------------------------------------------
        elif player_store_choice == "8":
            if player.pet is None:
                print("You need to purchase a pet first.")
            elif player.pet.has_shiny_collar:
                print("You already bought a shiny collar!")
            elif player.money >= SHINY_COLLAR_PRICE:
                player.pay_gold(SHINY_COLLAR_PRICE)
                player.pet.has_shiny_collar = True

                #ASCIII for collar
                collar = r"""
                                  ✧  ♦️  ✧  ♦️  ✧
                                 /================\
                                 \________________/
                    """
                print(collar)



                if player.pet.has_shiny_collar and player.pet.has_pet_glasses:
                    print("Your pet looks the coolest pet in the world of Ur")
                else:
                    print("Your pet is almost the coolest in all the land")
            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 9: PET ARMOR
        # ----------------------------------------------------
        elif player_store_choice == "9":
            if player.pet is None:
                print("You need to purchase a pet first.")
            elif player.pet.has_pet_armor:
                print("You already bought pet armor!")
            elif player.money >= PET_ARMOR_PRICE:
                player.pay_gold(PET_ARMOR_PRICE)
                player.pet.has_pet_armor = True
                player.pet.max_health += 4
                player.pet.health += 4
                print("Your pets health has gone up by 4.")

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


            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 10: COOL PET GLASSES
        # ----------------------------------------------------
        elif player_store_choice == "10":
            if player.pet is None:
                print("You need to purchase a pet first.")
            elif player.pet.has_pet_glasses:
                print("You already bought cool pet glasses!")
            elif player.money >= PET_GLASSES_PRICE:
                player.pay_gold(PET_GLASSES_PRICE)
                player.pet.has_pet_glasses = True

                #ASCIII for prt glasses
                pet_glasses = r"""
                                      .-----.   .-----.
                                     (       )-(       )
                                      '-----'   '-----'
                         """
                print(pet_glasses)


                if player.pet.has_shiny_collar and player.pet.has_pet_glasses:
                    print("Your pet looks the coolest pet in the world of Ur")
                else:
                    print("Your pet is almost the coolest in all the land")
            else:
                print("You do not have enough gold.")

        # ----------------------------------------------------
        # CHOICE 5: LEAVE
        # ----------------------------------------------------
        elif player_store_choice == "5":
            print("You leave the shop.")
            still_shopping = False

        # Pause only if the player is staying in the store.
        if still_shopping:
            input("Press Enter to continue...")