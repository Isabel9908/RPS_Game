import random

def battle_three_handed_beast(player):

    rock_arm_hp = 3
    paper_arm_hp = 3
    scissors_arm_hp = 3

    beast_alive = True

    print("\nA terrible roar shakes the land!")
    print("The Three-Handed Beast emerges!")

    while beast_alive:

        print("\nTHREE-HANDED BEAST")
        print("-------------------")

        print(f"Rock Arm HP:     {rock_arm_hp}")
        print(f"Paper Arm HP:    {paper_arm_hp}")
        print(f"Scissors Arm HP: {scissors_arm_hp}")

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
            "\nChoose your move:\n"
            "1. Rock\n"
            "2. Paper\n"
            "3. Scissors\n"
        )

        while player_choice not in ["1", "2", "3"]:
            player_choice = input(
                "\nChoose your move:\n"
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

        else:
            print("\nYou lose the clash!")
    
        input("\nPress Enter to continue...")

        beast_alive = False