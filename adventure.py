#!/usr/bin/env python3
"""The Lost Lighthouse — a text adventure."""

import textwrap

WIDTH = 76

# Print story text with a fixed line width.
def say(text=""):
    print(textwrap.fill(text, WIDTH) if text else "")
  
# Display numbered choices and validate player input.
def choose(options):
    for number, option in enumerate(options, 1):
        print(f"  {number}. {option}")
    print("  Q. Quit")
    while True:
        answer = input("> ").strip().lower()
        if answer == "q":
            return "quit"
        if answer.isdigit() and 1 <= int(answer) <= len(options):
            return int(answer)
        print(f"Please enter 1-{len(options)} or Q.")

# Check whether an item is in the inventory.
def has(inventory, item):
    return item in inventory

# Display a titled ending and its conclusion.
def ending(title, text):
    print()
    say("=" * 16 + f" {title} " + "=" * 16)
    say(text)
    say("=" * (34 + len(title)))

# Show everything currently in the player's inventory.
def show_inventory(inventory):
    if inventory:
        say("You carry: " + ", ".join(sorted(inventory)) + ".")
    else:
        say("Your pockets are empty.")

# Run the main entrance hall and coordinate all scenes.
def play_game():
    inventory = set()
    say("THE LOST LIGHTHOUSE")
    say("A storm has swallowed the coast. You are Greywake Lighthouse's keeper, "
        "and the great lamp has gone dark.")
    say("A ship is lost beyond the waves. It must find the harbor.")

    while True:
        print()
        say("In the entrance hall, rain creeps beneath the door. Stairs lead "
            "upward; a passage runs toward the sea.")
        show_inventory(inventory)
        choice = choose([
            "Search the keeper's desk.",
            "Climb to the lantern room.",
            "Explore the seaward passage.",
            "Inspect the locked iron door.",
            "Wait out the storm until dawn.",
        ])
        if choice == "quit":
            say("You abandon the lighthouse to the storm.")
            return
        if choice == 1:
            say("The desk holds charts and a cracked mug. Beneath a drawer you "
                "find a brass key.")
            inventory.add("brass key")
        elif choice == 2:
            if lantern_room(inventory):
                return
        elif choice == 3:
            if seaward_passage(inventory):
                return
        elif choice == 4:
            if iron_door(inventory):
                return
        elif choice == 5:
            ending(
                "THE LAST FOGHORN",
                "You wait in the keeper's chair until dawn. The sea falls quiet, "
                "but the ship is gone. Beyond the rocks, a broken mast drifts "
                "in the gray water. The lighthouse kept no one safe."
            )
            return

# Explore the lantern room and repair or attempt the great lamp.
def lantern_room(inventory):
    say("The lantern room is black. A small oil lantern stands by the wall.")
    if not has(inventory, "lantern"):
        choice = choose([
            "Take the oil lantern.",
            "Examine the great lamp.",
            "Return to the entrance hall.",
        ])
        if choice == "quit":
            return quit_game()
        if choice == 1:
            inventory.add("lantern")
            say("You take the lantern. Its flame holds.")
        elif choice == 2:
            say("The great lamp is intact, but cold and dry.")
        return False

    say("Your lantern reveals a rusted maintenance panel.")
    choice = choose([
        "Open the maintenance panel.",
        "Try to light the great lamp.",
        "Return to the entrance hall.",
    ])
    if choice == "quit":
        return quit_game()
    if choice == 1:
        if has(inventory, "brass key"):
            inventory.update(("lamp oil", "flint striker"))
            say("The brass key opens the panel. Inside are lamp oil and a "
                "flint striker.")
        else:
            say("The panel is locked. It needs a small brass key.")
    elif choice == 2:
        if has(inventory, "lamp oil") and has(inventory, "flint striker"):
            ending(
                "THE HARBOR LIGHT",
                "You refill the burner and strike the flint. The great lens "
                "shines across the black water. The ship answers with a horn "
                "and turns safely toward harbor."
            )
            return True
        say("The burner is dry, and you have no flame.")
    return False

# Explore the seaward passage and descend toward the cave.
def seaward_passage(inventory):
    say("The passage descends into a sea cave. Each wave shakes the stone.")
    choice = choose([
        "Enter the cave.",
        "Search the passage.",
        "Return to the entrance hall.",
    ])
    if choice == "quit":
        return quit_game()
    if choice == 1:
        return sea_cave(inventory)
    if choice == 2:
        if "dry tinder" not in inventory:
            inventory.add("dry tinder")
            say("Behind a loose stone you find dry tinder.")
        else:
            say("The passage has nothing more to offer.")
    return False

# Search the sea cave for rope and a usable signal flare.
def sea_cave(inventory):
    say("A ledge overlooks the surf. A half-sunken rowboat knocks against "
        "the rocks.")
    choice = choose([
        "Climb down to the rowboat.",
        "Read marks on the cave wall.",
        "Go back up the passage.",
    ])
    if choice == "quit":
        return quit_game()
    if choice == 1:
        if has(inventory, "rope"):
            if "signal flare" not in inventory:
                inventory.add("signal flare")
                say("Using the rope, you reach the boat and recover a signal flare.")
            else:
                say("The rowboat is empty.")
        else:
            say("The climb is too dangerous without a rope.")
    elif choice == 2:
        say("The old marks read: 'When the lamp is lost, the sea will answer fire.'")
        if "rope" not in inventory:
            inventory.add("rope")
            say("A rope hangs beneath the warning.")
    return False

# Unlock or listen at the sealed iron door.
def iron_door(inventory):
    say("The sealed iron door rattles in the storm.")
    choice = choose([
        "Unlock the door.",
        "Listen at the door.",
        "Return to the entrance hall.",
    ])
    if choice == "quit":
        return quit_game()
    if choice == 1:
        if has(inventory, "brass key"):
            say("The brass key opens the door. Beyond it, an emergency signal "
                "launcher waits.")
            return signal_room(inventory)
        say("The lock will not budge. You need a key.")
    elif choice == 2:
        say("Behind the iron you hear the ship's distant horn.")
    return False

# Search the signal room and potentially fire the emergency flare.
def signal_room(inventory):
    if has(inventory, "signal flare"):
        say("You see the struggling ship through a broken window.")
        choice = choose([
            "Load and fire the signal flare.",
            "Return to the entrance hall.",
        ])
        if choice == "quit":
            return quit_game()
        if choice == 1:
            ending(
                "A WARNING IN THE SKY",
                "The flare arcs red through the rain. The ship changes course "
                "and reaches harbor safely. Its captain thanks you and asks "
                "you to repair the lighthouse lamp."
            )
            return True
        return False

    say("The launcher is empty. A note says spare flares are in the sea cave.")
    choice = choose([
        "Search the room.",
        "Return to the entrance hall.",
    ])
    if choice == "quit":
        return quit_game()
    if choice == 1:
        if has(inventory, "dry tinder"):
            say("You pocket the dry tinder for later use.")
        else:
            say("You find only dust and faded weather reports.")
    return False

# Quit the current game and report that the player left.
def quit_game():
    say("You leave the lighthouse to the storm.")
    return True

# Ask whether the player wants to begin another game.
def ask_replay():
    while True:
        answer = input("\nPlay again? (y/n) > ").strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no", "q", "quit"):
            return False
        print("Please answer Y or N.")

# Start the game and repeat it if the player chooses to replay.
def main():
    say("A storm rises over Greywake Point...")
    while True:
        play_game()
        if not ask_replay():
            say("The lighthouse fades into the rain. Farewell, keeper.")
            break

if __name__ == "__main__":
    main()
