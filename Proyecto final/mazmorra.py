print("⚔️ Welcome to the Adventure of the Sword of Eldoria ⚔️")
print("In the shadows of the ancient forests of Lóthlorien, you awaken,")
print("a young adventurer destined to change the fate of Middle-earth.")
print("Ahead of you, two paths shrouded in mist diverge:")
print("1) Left — the dark and whispering forest")
print("2) Right — the moonlit path")

choice = input("Type 1 for Left or 2 for Right: ")

if choice == "1":
    print("\nYou enter the dark forest where the whispers of the trees seem alive...")
    print("Suddenly, an elven guardian appears.")
    print("What do you do?")
    print("1) Talk to the elf")
    print("2) Run away quickly")

    second_choice = input("Type 1 or 2: ")

    if second_choice == "1":
        print("\nThe elf listens and decides to help you on your quest. You have gained an ally!")
        print("You advance toward an ancient ruin covered in vines.")
        print("Do you want to explore the ruin or rest for a moment?")
        print("1) Explore the ruin")
        print("2) Rest")

        third_choice = input("Type 1 or 2: ")

        if third_choice == "1":
            print("\nInside the ruin, you find the Sword of Eldoria, shining and powerful. Victory!")
        elif third_choice == "2":
            print("\nWhile resting, a group of orcs finds you.")
            print("Do you try to fight or run?")
            print("1) Fight")
            print("2) Run")

            fourth_choice = input("Type 1 or 2: ")

            if fourth_choice == "1":
                print("\nWith the elf's help, you defeat the orcs. You're alive but wounded. Open ending.")
            elif fourth_choice == "2":
                print("\nYou successfully escape but lose the sword. Sad ending.")
            else:
                print("\nYou don’t understand your choice and are captured. The end.")
        else:
            print("\nInvalid choice. The elf leaves and you are alone. The end.")

    elif second_choice == "2":
        print("\nYou flee the forest and get lost in the darkness. End of the adventure.")
    else:
        print("\nYou don’t understand your choice and freeze. End of the adventure.")

elif choice == "2":
    print("\nYou follow the moonlit path, cautiously moving through the shadows.")
    print("You reach an old bridge creaking beneath your feet.")
    print("What do you do?")
    print("1) Cross the bridge")
    print("2) Investigate the strange sound beside the bridge")

    second_choice = input("Type 1 or 2: ")

    if second_choice == "1":
        print("\nYou cross the bridge successfully and arrive at a friendly village. You have found shelter!")
        print("The villagers invite you to a feast in your honor.")
        print("Do you want to join the feast or rest at the inn?")
        print("1) Join the feast")
        print("2) Rest at the inn")

        third_choice = input("Type 1 or 2: ")

        if third_choice == "1":
            print("\nDuring the feast, a stranger offers you a secret map.")
            print("Do you accept the map or decline?")
            print("1) Accept")
            print("2) Decline")

            fourth_choice = input("Type 1 or 2: ")

            if fourth_choice == "1":
                print("\nThe map leads you to a hidden treasure. You're rich! Happy ending.")
            elif fourth_choice == "2":
                print("\nYou decline and enjoy the feast peacefully. Peaceful ending.")
            else:
                print("\nYou don’t understand your choice and the stranger disappears. The end.")

        elif third_choice == "2":
            print("\nYou rest well and prepare for the next day of adventures. Open ending.")
        else:
            print("\nInvalid choice. You remain alone in the dark. The end.")

    elif second_choice == "2":
        print("\nA wild wolf appears and forces you to retreat.")
        print("Do you want to face it or run into the forest?")
        print("1) Face it")
        print("2) Run")

        third_choice = input("Type 1 or 2: ")

        if third_choice == "1":
            print("\nYou fight bravely and scare the wolf away. You're alive but tired. Open ending.")
        elif third_choice == "2":
            print("\nYou run into the forest and get lost. Sad ending.")
        else:
            print("\nYou don’t understand your choice and the wolf attacks you. The end.")

    else:
        print("\nYou don’t understand your choice and freeze. End of the adventure.")

else:
    print("\nInvalid option, you lose your chance.")

# Final farewell message
print("\nAfter many trials and decisions, you reach the end of your journey.")
print("The Sword of Eldoria shines in your hands, and you know you have changed the fate of Middle-earth.")
print("Thank you for playing this adventure. Until next time, brave adventurer! ⚔️✨")