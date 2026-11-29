from AdventureManagement.Adventure import Adventure
from AdventureManagement.Scene import Scene


class AreaCreationForm:

    def display (self):

        print("\n================================")
        print("         CREATE AN AREA")
        print("================================")

        title = self.get_required_input ("Area title: ", "An area title is required. Please try again.")
        description = self.get_required_input ("Area description: ", "An area description is required. Please try again.")

        adventure = Adventure(title, description)

        print("\n--- ADD SCENES ---")
        print("Enter the scenes that make up your area.")
        print("Enter 0 when you are finished.")

        adding_scenes = True

        while adding_scenes:

            print(f"\nScenes created: {len(adventure.get_scenes())}")

            name = input("\nScene name (or 0 to finish): ").strip()

            if name == "0":

                if not adventure.get_scenes ():
                    print ("\nAn adventure must contain at least one scene.")
                    print ("Please add a scene before continuing.")

                else:
                    
                    adding_scenes = False

            else:

                if not name:
                    print ("\nA scene name is required.")

                else:
                    scene_description = self.get_required_input("Scene description: ", "A scene description is required. Please try again.")

                    scene = Scene(name, scene_description)
                    adventure.add_scene(scene)

                    print(f"\nScene '{name}' added successfully!")

        # uses connect_scene method to connect scenes to each other
        if len (adventure.get_scenes ()) >= 2:
            self.connect_scenes (adventure)

        # starting scene selection gets displayed
        self.select_starting_scene (adventure)

        return adventure

    # Method for scene connections
    def connect_scenes(self, adventure):

        scenes = adventure.get_scenes()

        if len(scenes) < 2:
            print("\nAt least two scenes are required to create connections.")
            return

        connecting = True

        print("\n================================")
        print("         CONNECT SCENES")
        print("================================")

        while connecting:

            print("\nAvailable scenes:")

            for index, scene in enumerate(scenes, start=1):
                print(f"{index}. {scene.name}")

            print("\nEnter 0 when you are finished connecting scenes.")

            first_choice = input("\nSelect the first scene: ").strip()

            if first_choice == "0":
                connecting = False

            elif first_choice.isdigit():

                first_index = int(first_choice) - 1

                if first_index < 0 or first_index >= len(scenes):
                    print("\nInvalid scene selection.")

                else:
                    second_choice = input("Select the second scene: ").strip()

                    if second_choice.isdigit():

                        second_index = int(second_choice) - 1

                        if second_index < 0 or second_index >= len(scenes):
                            print("\nInvalid scene selection.")

                        else:
                            first_scene = scenes[first_index]
                            second_scene = scenes[second_index]

                            if first_scene is second_scene:
                                print("\nA scene cannot connect to itself.")

                            elif second_scene in first_scene.connections:
                                print("\nThese scenes are already connected.")

                            else:
                                first_scene.add_connection(second_scene)

                                print(
                                    f"\n{first_scene.name} connected to "
                                    f"{second_scene.name}!"
                                )

                    else:
                        print("\nInvalid scene selection.")

            else:
                print("\nInvalid scene selection.")

    # Method to select starting scenes in an adventure area
    def select_starting_scene (self, adventure):
        scenes = adventure.get_scenes ()

        if not scenes:
            print ("\nNo scenes available to select.")
            return

        print("\n================================")
        print("        SELECT STARTING SCENE")
        print("================================")

        for index, scene in enumerate (scenes, start = 1):
            print (f"{index}. {scene.name}")

        selection_made = False

        while not selection_made:
            choice = input ("\nSelect the starting scene: ").strip ()

            if choice.isdigit ():
                scene_index = int (choice) - 1

                if 0 <= scene_index < len (scenes):
                    adventure.set_starting_scene (scenes [scene_index])
                    selection_made = True
                    print (f"\n'{scenes[scene_index].name}' set as the starting scene.")

                else:
                    print ("\nInvalid selection. Please choose a listed scene.")

            else:
                print ("\nPlease enter a number.")

    # Reusable method for any required text input.
    def get_required_input (self, prompt, error_message):
        valid_input = False
        user_input = ""

        while not valid_input:
            user_input = input (prompt).strip ()

            if user_input:
                valid_input = True

            else:
                print (f"\n{error_message}")

        return user_input