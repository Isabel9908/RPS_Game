
# ============================================================
# STUDENT IMPLEMENTATION FILE
# Complete each function below according to its docstring.
# Do not change the provided function names or parameters.
# ============================================================

import sys
import random

from game_utils import Player, Pet, Enemy
from text import (
    FIGHT_RUN_MESSAGE,
    VALID_FIGHT_RUN_CHOICES,
    FIGHT_RUN_REPEAT_MESSAGE,
    RPS_MESSAGE,
    VALID_RPS_CHOICES,
    RPS_REPEAT_MESSAGE,
)
from constants import RPS_MAP


#######################################################
# HELPERS
#######################################################

def check_if_win_or_dead(
    player: Player | Pet,
    enemy: Enemy
) -> tuple[bool, str]:
    """Check whether the active fighter or enemy has been defeated."""

    if enemy.health <= 0:
        return True, "player"

    if player.health <= 0:
        return True, "enemy"

    return False, ""


def fight_or_run(player: Player | Pet, enemy: Enemy) -> str:
    """Ask the player whether they want to fight or run."""

    fight_message = FIGHT_RUN_MESSAGE
    fight_message = fight_message.replace("~ENEMYNAME~", enemy.name)
    fight_message = fight_message.replace("~HEALTH~", str(player.health))

    fight_run_choice = input(fight_message)

    while fight_run_choice not in VALID_FIGHT_RUN_CHOICES:
        fight_run_choice = input(FIGHT_RUN_REPEAT_MESSAGE)

    return fight_run_choice


def determine_rps_winner(
    player_rps_choice: int,
    enemy_rps_choice: int
) -> int:
    """Display the choices and return 1 for player, 2 for enemy, 3 for draw."""

    player_choice_text = RPS_MAP[player_rps_choice]
    enemy_choice_text = RPS_MAP[enemy_rps_choice]

    print()
    print(f"You picked: {player_choice_text}")
    print(f"They picked: {enemy_choice_text}")
    print()

    # ASCII art for the player's choice.
    if player_rps_choice == 1:
        print(r"""
          ______
        _/      \__
       /  \  .      \
      |    \    .    |
      |  .   \       |
       \      \  .  /
        \__________/
        """)

    elif player_rps_choice == 2:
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

    elif player_rps_choice == 3:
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
                /  \     /  \
               |    |   |    |
                \__/     \__/
        """)

    if player_rps_choice == enemy_rps_choice:
        print(f"You both chose {player_choice_text}")
        return 3

    elif (
        (player_rps_choice == 1 and enemy_rps_choice == 3)
        or (player_rps_choice == 2 and enemy_rps_choice == 1)
        or (player_rps_choice == 3 and enemy_rps_choice == 2)
    ):
        print(
            f"You win! {player_choice_text} "
            f"beats {enemy_choice_text}"
        )
        return 1

    else:
        print(
            f"You lose! {enemy_choice_text} "
            f"beats {player_choice_text}"
        )
        return 2


def handle_outcome(
    rps_outcome: int,
    player: Player | Pet,
    enemy: Enemy
):
    """Apply damage based on the result of a Rock-Paper-Scissors round."""

    if rps_outcome == 1:
        dmg_amount = random.randint(player.min_damage, player.max_damage)
        print(f"You deal {dmg_amount} damage to the enemy!")
        enemy.take_damage(dmg_amount)

    elif rps_outcome == 2:
        dmg_amount = random.randint(enemy.min_damage, enemy.max_damage)
        print(f"You take {dmg_amount} damage!")
        player.take_damage(dmg_amount)

    elif rps_outcome == 3:
        print("Draw! No damage taken.")


def rps(player: Player | Pet, enemy: Enemy) -> int:
    """Run one Rock-Paper-Scissors round."""

    player_rps_choice = input(RPS_MESSAGE)

    while player_rps_choice not in VALID_RPS_CHOICES:
        player_rps_choice = input(RPS_REPEAT_MESSAGE)

    enemy_rps_choice = enemy.rps_choice()

    return determine_rps_winner(
        int(player_rps_choice),
        enemy_rps_choice
    )


def flee():
    """Display a message indicating that the fighter fled the battle."""

    print("You have fled the battle and have returned back to town.")


def defeat():
    """Display the game-over message and end the program."""

    print("Your health is now at 0.")
    print("GAME OVER, better luck next time.")
    input()
    sys.exit()


def victory(player: Player, enemy: Enemy):
    """Display the defeated enemy and award the player gold."""

    print()
    print(f"Good job, You defeated {enemy.name}!")

    gold = random.randint(5, 10)
    print(f"Gold earned: {gold}")

    # Gold earned while playing as the pet is added to the player's money.
    player.money += gold


#######################################################
# MAIN FUNCTION
#######################################################

def battle(player: Player):
    """Run one complete battle, allowing the pet to take over if needed."""

    # Tell Mypy that the active fighter can be a Player or a Pet.
    active_fighter: Player | Pet = player

    # If the player was defeated previously, their pet starts this battle.
    if player.is_using_pet:
        if player.pet is None:
            defeat()
            return
        active_fighter = player.pet

    # If the player has just been defeated, switch to the pet.
    if player.health <= 0:
        if player.pet is None:
            defeat()
            return

        player.is_using_pet = True
        player.money = 0
        active_fighter = player.pet

    # A defeated pet cannot continue fighting.
    if active_fighter is player.pet and active_fighter.health <= 0:
        print("Your pet has been defeated.")
        defeat()
        return

    enemy = Enemy(
        name="Clarg'ar",
        health=6,
        min_damage=1,
        max_damage=3
    )

    # ASCII art for the enemy.
    print(r"""
          .--------.
       _/   >    <  \_
      /  \  ______  /  \
     |    \/      \/    |
     |    |  !!!  |     |
     |    |_______|     |
      \___/|      |\____/
         / |      | \
    ____/  |      |  \____
   /       |      |       \
  /________|      |________\
       /   |      |   \
      /____|______|____\
    """)

    fight_run_choice = fight_or_run(active_fighter, enemy)

    if fight_run_choice == "2":
        flee()
        input("Press Enter to continue...")
        return

    # ASCII art for the swords, shown when the player chooses to fight.
    print(r"""
                     /\      /\
                    /  \    /  \
                    \  /    \  /
                     \/      \/
                     ||      ||
                   ==||==  ==||==
                    [==]    [==]
                     /_\     /_\
    """)

    # Continue fighting until the enemy or active fighter is defeated.
    while enemy.health > 0:
        rps_outcome = rps(active_fighter, enemy)
        handle_outcome(rps_outcome, active_fighter, enemy)

        # If the player is defeated, their pet takes over this same fight.
        if active_fighter is player and player.health <= 0:
            if player.pet is None:
                defeat()
                return

            print("Your pet steps in to continue the fight!")
            player.is_using_pet = True
            player.money = 0
            active_fighter = player.pet

            if active_fighter.health <= 0:
                print("Your pet has been defeated.")
                defeat()
                return

            print(
                f"{active_fighter.name} has "
                f"{active_fighter.health} health remaining."
            )

        # If the pet is defeated, the game ends.
        elif active_fighter is player.pet and active_fighter.health <= 0:
            print("Your pet has been defeated.")
            defeat()
            return

        # The enemy may have been defeated in the latest round.
        if enemy.health <= 0:
            break

        input("Press Enter to continue...")

    # The player or pet defeated the enemy.
    victory(player, enemy)

    # Pause before returning to town.
    input("Press Enter to continue...")