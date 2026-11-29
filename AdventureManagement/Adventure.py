import uuid


class Adventure:

    def __init__ (self, title, description):
        # ID initializer for areas
        self.area_id = f"area_{uuid.uuid4 ().hex}"
        self.title = title
        self.description = description
        self.scenes = []
        self.starting_scene = None

    def add_scene (self, scene):
        self.scenes.append (scene)

    def get_scenes (self):
        return self.scenes

    def set_starting_scene (self, scene):
        if scene not in self.scenes:
            raise ValueError ("Starting scene must belong to this adventure.")

        self.starting_scene = scene

    # Serialization for adventures
    def to_dict (self):
        return {
            "area_id": self.area_id,
            "title": self.title,
            "description": self.description,
            "starting_scene_id": (
                self.starting_scene.scene_id
                if self.starting_scene else None
            ),
            "scenes": [
                {
                    "scene_id": scene.scene_id,
                    "name": scene.name,
                    "description": scene.description,
                    "connections": [
                        connection.scene_id
                        for connection in scene.connections
                    ]
                }
                for scene in self.scenes
            ]
        }

