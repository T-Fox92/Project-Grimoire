import uuid

from UserInterface.AreaCreationForm import AreaCreationForm
from UserInterface.CharacterCreationMenu import CharacterCreationMenu
from AdventureManagement.TutorialAdventure import create_tutorial_adventure
from AdventureManagement.CombatManager import CombatManager
from AdventureManagement.ExplorationManager import ExplorationManager
from CharacterManagement.ProgressionManager import ProgressionManager
from SaveGameManagement.SaveGameManager import SaveGameManager
from SubmissionValidation.AdventureValidator import AdventureValidator
from SubmissionValidation.ContentSubmission import ContentSubmission
from SubmissionValidation.SubmissionManager import SubmissionManager



class MainMenu:

    def __init__ (self):
        self.current_character = None
        self.current_adventure = None
        self.current_scene = None
        self.save_manager = SaveGameManager ()
        self.submission_manager = SubmissionManager ()

    def display (self):
        running = True

        while running:
            print("\n================================")
            print("       PROJECT GRIMOIRE")
            print("================================")
            print("1. Create Character")
            print("2. Load Game")
            print("3. Save Game")
            print("4. Create Adventure")
            print("5. Exit")
            print("================================")

            choice = input ("Select an option: ")

            if choice == "1":
                self.create_character()

            elif choice == "2":
                self.load_game ()

            elif choice == "3":
                self.save_game ()

            elif choice == "4":
                self.create_adventure ()

            elif choice == "5":
                print ("Thank you for playing Project Grimoire!")
                running = False

            else:
                print ("\nInvalid selection. Please choose 1, 2, 3, 4, or 5.")

    def create_character (self):
        menu = CharacterCreationMenu()
        self.current_character = menu.create_character()

        if self.current_character is not None:
            self.play_tutorial()

    def create_adventure (self):
        form = AreaCreationForm()
        validator = AdventureValidator()

        adventure = form.display ()

        # Convert the adventure into JSON-compatible data
        adventure_data = adventure.to_dict ()

        # Collect creator attribution
        creator = self.get_creator_name ()

        # Create the submission package
        submission = ContentSubmission (
            submission_id = f"submission_{uuid.uuid4 ().hex}",
            content_type="Adventure",
            creator = creator,
            content = adventure_data,
            target_area_id = adventure.area_id
        )

        # Validate the submission
        errors = self.submission_manager.validate_submission (
            submission,
            validator
        )

        if errors:
            print ("\nAdventure could not be submitted:")

            for error in errors:
                print (f"- {error}")

            return

        # Export the validated submission
        try:
            submission_path = self.submission_manager.export_submission (
                submission
            )

            print ("\n================================")
            print("   ADVENTURE SUCCESSFULLY SUBMITTED")
            print("================================")
            print(f"Title: {adventure.title}")
            print(f"Creator: {creator}")
            print(f"Submission ID: {submission.submission_id}")
            print(f"Saved to: {submission_path}")

        except OSError as error:
            print (f"\nCould not save submission: {error}")

    # Method that allows content creators to either submit a name for accreditation 
    # or to remain anonymous if desired
    def get_creator_name (self):

        choosing_credit = True

        while choosing_credit:

            print("\n================================")
            print("       SUBMISSION DETAILS")
            print("================================")
            print("1. Include my name")
            print("2. Submit anonymously")

            choice = input ("\nSelect an option: ").strip ()

            if choice == "1":
                creator = input ("Enter your creator name: ").strip ()

                if creator:
                    return creator

                else:
                    print ("\nNo name was entered.")
                    confirm = input (
                        "Would you like to submit anonymously? (y/n): "
                    ).strip().lower()

                    if confirm == "y":
                        return "Anonymous"

                    elif confirm == "n":
                        print ("\nReturning to submission details.")

                    else:
                        print ("\nInvalid selection. Please try again.")

            elif choice == "2":
                return "Anonymous"

            else:
                print ("Invalid selection. Please choose 1 or 2.")

    def save_game(self):

        if (self.current_character is None or
                self.current_adventure is None or
                self.current_scene is None):
            print("\nThere is no active game to save.")
            return

        print("\nAvailable save slots:")

        for slot in self.save_manager.get_available_slots():
            status = "Occupied" if slot["occupied"] else "Empty"
            print(f"{slot['slot']}. {status}")

        try:
            slot = int(input("\nChoose a save slot (1-50): "))

            confirm = False

            if self.save_manager.get_available_slots()[slot - 1]["occupied"]:
                answer = input("Overwrite this save? (y/n): ").lower()

                if answer != "y":
                    print("\nSave cancelled.")
                    return

                confirm = True

            result = self.save_manager.save_game(
                slot,
                self.current_character,
                self.current_adventure,
                self.current_scene,
                confirm_overwrite=confirm
            )

            if result:
                print("\nGame saved successfully!")

        except (ValueError, IndexError):
            print("\nInvalid save slot.")


    def load_game(self):

        print("\nAvailable save slots:")

        slots = self.save_manager.get_available_slots()

        for slot in slots:
            status = "Occupied" if slot["occupied"] else "Empty"
            print(f"{slot['slot']}. {status}")

        try:
            slot = int(input("\nChoose a save slot (1-50): "))

            loaded_game = self.save_manager.load_game(slot)

            if loaded_game is None:
                print("\nThat save slot is empty.")
                return

            self.current_character = loaded_game["character"]
            self.current_adventure = loaded_game["adventure"]
            self.current_scene = loaded_game["current_scene"]

            print(f"\nWelcome back, {self.current_character.name}!")
            print(f"Resuming: {self.current_adventure.title}")

            progression_manager = ProgressionManager()
            combat_manager = CombatManager(progression_manager)
            exploration_manager = ExplorationManager(combat_manager)

            self.current_scene = exploration_manager.start_exploration(
                self.current_character,
                self.current_adventure,
                self.current_scene
            )

        except ValueError as error:
            print(f"\nCould not load game: {error}")


    def play_tutorial (self):

        self.current_adventure = create_tutorial_adventure ()

        progression_manager = ProgressionManager()
        combat_manager = CombatManager (progression_manager)
        exploration_manager = ExplorationManager (combat_manager)

        self.current_scene = exploration_manager.start_exploration (self.current_character, self.current_adventure)