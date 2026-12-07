import random
import sys
def battle_three_handed_beast(player):
   
    
    rock_arm_hp = 50
    paper_arm_hp = 35
    scissors_arm_hp = 45
    is_blinded = False
    beast_alive = True
    bleed_turns = 0
    print("\nYou follow a distant roar into the wilderness...")

    print("\nThe farther you travel, the larger the footprints become.")

    print("\nSoon, the footprints no longer look human.")

    print("\nBefore you stands a dark cave hidden among the rocks.")
    print(r"""
                _____________
             __/             \__
           _/                   \_
          /                       \
         /         CAVE            \
        /___________________________\
""")

    input("\nPress Enter to investigate...")

    print("\nThe ground trembles as something begins to move within.")

    print("\nA gigantic figure crawls from the darkness...")

    print("\n=====================================")
    print(" THE THREE-HANDED BEAST FLIES OUT OF THE CAVE SCREECHING!")
    print("=====================================")
    print(r"""
                  /\___/\
                 ( x   x )
                 /   v   \
            ____/| /\ /\ |\____
           /     | \/ \/ |     \
          /      | /\ /\ |      \
         /   ___/| \/ \/ |\___   \
        /___/    |_______|    \___\
      _/  \___/   |   \___/  \_
     /             |             \
     \__   __      |      __   __/
        \_/  \     |     /  \_/
                \  |  /
                 \ | /
                  \|/
                  ||
                 /||\
                /_||_\
""")
    input("\nPress Enter to face the Beast...")
    print(f"\nYour Health: {player.health}")

    while beast_alive:
        
        if bleed_turns > 0:
            print("You lose 1 HP from bleeding.")
            player.health = max(0, player.health - 1)
            bleed_turns -= 1
            print(f"Bleeding turns remaining: {bleed_turns}")
      
   
        print("\nTHREE-HANDED BEAST")
        print("-------------------")
        print(f"Rock Arm HP:     {rock_arm_hp}")
        print(f"Paper Arm HP:    {paper_arm_hp}")
        print(f"Scissors Arm HP: {scissors_arm_hp}")
        print("-------------------")
        print(f"\nYour Health: {player.health}")
        
        living_arms = []

        if rock_arm_hp > 0:
            living_arms.append("Rock Arm")

        if paper_arm_hp > 0:
            living_arms.append("Paper Arm")

        if scissors_arm_hp > 0:
            living_arms.append("Scissors Arm")

        active_arm = random.choice(living_arms)

        print(f"\nThe {active_arm} attacks!")

        player_choice = input(
            "\nYou stand your ground and fight!:\n"
            "1. Rock\n"
            "2. Paper\n"
            "3. Scissors\n"
        )

        while player_choice not in ["1", "2", "3"]:
            player_choice = input(
                "\nNot a valid choice, choose another move:\n"
                "1. Rock\n"
                "2. Paper\n"
                "3. Scissors\n"
            )

        enemy_choice = random.randint(1, 3)

        print(f"\nYou chose {player_choice}")
        print(f"The {active_arm} chose {enemy_choice}")
        if player_choice == str(enemy_choice):
            print("\nIt's a tie!")

        elif (
        (player_choice == "1" and enemy_choice == 3)
        or (player_choice == "2" and enemy_choice == 1)
        or (player_choice == "3" and enemy_choice == 2)
):
            print("\nYou win the clash!")
            

            if is_blinded:

                damage = 1

                print("\nBLINDED!")
                print("Your attack only deals 1 damage!")

                is_blinded = False

            else:

                damage = random.randint(
                    player.min_damage,
                    player.max_damage
                )

            print(f"You deal {damage} damage!")
            pet_damage = 0

            if player.pet is not None:

                pet_damage = random.randint(
                player.pet.min_damage,
                player.pet.max_damage
    )

                print(
                    f"Your {player.pet.name} helps!"
    )

                print(
                    f"It deals {pet_damage} damage!"
    )

            if active_arm == "Rock Arm":
                rock_arm_hp = max(
                0,
                rock_arm_hp - (damage + pet_damage)
)
                print(f"Rock Arm HP is now {rock_arm_hp}")
                if rock_arm_hp <= 0:
                    print("\nThe Rock Arm has been severed!")
                
            elif active_arm == "Paper Arm":
                paper_arm_hp = max(
                0,
                paper_arm_hp - (damage + pet_damage)
)
                print(f"Paper Arm HP is now {paper_arm_hp}")
                if paper_arm_hp <= 0:

                    print("\nThe Paper Arm has been severed!")
            elif active_arm == "Scissors Arm":
                scissors_arm_hp = max(
                0,
                scissors_arm_hp - (damage + pet_damage)
)
                print(f"Scissors Arm HP is now {scissors_arm_hp}")
                if scissors_arm_hp <= 0:
                    print("\nThe Scissors Arm has been severed!")

        else:
            print("\nYou lose the clash!")
            
            if active_arm == "Rock Arm":
                print("The Rock Arm crushes you!")
                player.health = max(0, player.health - 10)

            elif active_arm == "Paper Arm":
                print("The Paper Arm wraps around your face!")
                print("You are blinded!")
                player.health = max(0, player.health - 4)
                is_blinded = True
            elif active_arm == "Scissors Arm":
                print("The Scissors Arm slices deep!")
                player.health = max(0, player.health - 5)
                print("You are bleeding!")
                bleed_turns = 3

        input("\nPress Enter to continue...")
        print()
        print()
        print()
        print()
        print()
        if player.health <= 0:
            print("\nYou collapse before the Three-Handed Beast.")
            print("The beast has defeated you.")
            print(r"""
               /\___/\
              ( o   o )
              /   v   \
         ____/| /\ /\ |\____
        /     | \/ \/ |     \
  /\/\/\       /\/\/\       /\/\/\
 ██████╗  █████╗ ███╗   ███╗███████╗
██╔════╝ ██╔══██╗████╗ ████║██╔════╝
██║  ███╗███████║██╔████╔██║█████╗
██║   ██║██╔══██║██║╚██╔╝██║██╔══╝
╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗
 ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝
 ██████╗ ██╗   ██╗███████╗██████╗
██╔═══██╗██║   ██║██╔════╝██╔══██╗
██║   ██║██║   ██║█████╗  ██████╔╝
██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗
╚██████╔╝ ╚████╔╝ ███████╗██║  ██║
 ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝

=====================================
            SECRET ENDING
=====================================
          THE BEAST ENDURES
=====================================

The cave grows silent.
The Three-Handed Beast retreats
into the darkness.
Only the handprints remain.

Awaiting the next challenger.
""")
            print("\nGAME OVER")

            input("\nPress Enter to exit...")
            sys.exit()

            beast_alive = False
        if (
            rock_arm_hp <= 0
            and paper_arm_hp <= 0
            and scissors_arm_hp <= 0
):
            print("\nThe final arm crashes to the ground.")

            print("\nThe Three-Handed Beast lets out one last roar.")

            print("\nThe creature collapses.")

            print("\nYou have defeated the legendary Three-Handed Beast!")

            print("\nSECRET ENDING ACHIEVED!")
            print("\nThe The Land of Ur thanks you for defeating the Beast!")

            input("\nPress Enter to view your ending...")

            print("The town crowns you as the...")
            print(r"""
██████╗ ███████╗ █████╗ ███████╗████████╗
██╔══██╗██╔════╝██╔══██╗██╔════╝╚══██╔══╝
██████╔╝█████╗  ███████║███████╗   ██║
██╔══██╗██╔══╝  ██╔══██║╚════██║   ██║
██████╔╝███████╗██║  ██║███████║   ██║
╚═════╝ ╚══════╝╚═╝  ╚═╝╚══════╝   ╚═╝

 ███████╗██╗      █████╗ ██╗   ██╗███████╗██████╗
 ██╔════╝██║     ██╔══██╗╚██╗ ██╔╝██╔════╝██╔══██╗
 ███████╗██║     ███████║ ╚████╔╝ █████╗  ██████╔╝
 ╚════██║██║     ██╔══██║  ╚██╔╝  ██╔══╝  ██╔══██╗
 ███████║███████╗██║  ██║   ██║   ███████╗██║  ██║
 ╚══════╝╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
""")
            print(r"""
               /\___/\
              ( X   X )
              /   ~   \
         ____/| /\ /\ |\____
        /     | \/ \/ |     \
  \/\/\/       \/\/\/       \/\/\/""")
            print("Thank You For Playing!")
            sys.exit()

            beast_alive = False
