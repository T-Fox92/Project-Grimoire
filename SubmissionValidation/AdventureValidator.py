class AdventureValidator:

    def validate_adventure (self, adventure_data):
        errors = []

        # Check the overall data structure
        if not isinstance (adventure_data, dict):
            return ["Adventure data must be a dictionary."]

        # Check the adventure title
        title = adventure_data.get ("title")

        if not isinstance (title, str) or not title.strip ():
            errors.append ("Adventure title is required.")

        # Check the adventure description
        description = adventure_data.get ("description")

        if not isinstance (description, str) or not description.strip ():
            errors.append ("Adventure description is required.")

        # Check that at least one scene exists
        scenes = adventure_data.get("scenes")

        if not isinstance (scenes, list) or not scenes:
            errors.append ("An adventure must contain at least one scene.")
            return errors

        # Collect scene IDs for connection validation
        scene_ids = [] # Personal note, I've typed scenes so much it's starting to not look like a real word

        for scene in scenes:
            if isinstance (scene, dict):
                scene_id = scene.get ("scene_id")

                if scene_id is not None:
                    scene_ids.append (scene_id)

        # check individual scenes
        for scene in scenes:

            if not isinstance (scene, dict):
                errors.append ("Every scene must contain valid scene data.")
                continue

            name = scene.get ("name")
            description = scene.get ("description")

            if not isinstance (name, str) or not name.strip ():
                errors.append ("Every scene must have a name.")

            if not isinstance (description, str) or not description.strip ():
                errors.append (f"Scene '{name or 'unnamed'}' must have a description.")

        # Check scene connections
        connections = scene.get ("connections")

        if not isinstance (connections, list):
            errors.append (f"Scene '{name or 'Unnamed'}' has an invalid connection.")

        # Check the starting scene
        starting_scene_id = adventure_data.get ("starting_scene_id")

        if starting_scene_id is None:
            errors.append ("A starting scene must be selected.")

        elif starting_scene_id not in scene_ids:
            errors.append ("The starting scene must belong to this adventure.")

            
        return errors
    