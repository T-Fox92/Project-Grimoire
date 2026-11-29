import uuid


class Scene:

    def __init__ (self, name, description):
        # ID constructor
        self.scene_id = f"scene_{uuid.uuid4().hex}"
        self.name = name
        self.description = description
        self.connections = []
        self.enemies = []

    # Handles adding enemies to a given scene location
    def add_enemy (self, enemy):
        self.enemies.append (enemy)

    # Handles connecting scenes back and fourth with each other
    # Includes validation
    def add_connection (self, scene):
        if scene is self:
            raise ValueError ("A scene cannot connect to itself.")

        if scene not in self.connections:
            self.connections.append (scene)

        if self not in scene.connections:
            scene.connections.append (self)