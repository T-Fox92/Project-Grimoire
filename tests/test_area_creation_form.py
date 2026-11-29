from UserInterface.AreaCreationForm import AreaCreationForm
from AdventureManagement.Adventure import Adventure
from AdventureManagement.Scene import Scene


def test_area_creation_form_creates_adventure(monkeypatch):

    inputs = iter([
        "Forgotten Forest",
        "An ancient forest.",
        "Forest Entrance",
        "The entrance to the forest.",
        "Ancient Ruins",
        "Old ruins covered in moss.",
        "0", # Finish adding scenes
        "0", # Finish connecting scenes
        "1" # Select starting scene
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    form = AreaCreationForm()
    adventure = form.display()

    assert adventure.title == "Forgotten Forest"
    assert adventure.description == "An ancient forest."
    assert len(adventure.get_scenes()) == 2
    assert adventure.get_scenes()[0].name == "Forest Entrance"
    assert adventure.get_scenes()[1].name == "Ancient Ruins"
    assert adventure.starting_scene == adventure.get_scenes () [0]

def test_connect_scenes_creates_bidirectional_connection(monkeypatch):

    adventure = Adventure("Test Area", "Test description.")

    scene_a = Scene("Forest", "A forest.")
    scene_b = Scene("Ruins", "Ancient ruins.")

    adventure.add_scene(scene_a)
    adventure.add_scene(scene_b)

    inputs = iter(["1", "2", "0"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    form = AreaCreationForm()
    form.connect_scenes(adventure)

    assert scene_b in scene_a.connections
    assert scene_a in scene_b.connections

def test_connect_scenes_prevents_duplicates(monkeypatch):

    adventure = Adventure("Test Area", "Test description.")

    scene_a = Scene("Forest", "A forest.")
    scene_b = Scene("Ruins", "Ancient ruins.")

    adventure.add_scene(scene_a)
    adventure.add_scene(scene_b)

    scene_a.add_connection(scene_b)

    inputs = iter(["1", "2", "0"])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    form = AreaCreationForm()
    form.connect_scenes(adventure)

    assert len(scene_a.connections) == 1
    assert len(scene_b.connections) == 1

def test_blank_area_title_prompts_again(monkeypatch):

    inputs = iter([
        "",
        "Forgotten Forest",
        "An ancient forest.",
        "Forest Entrance",
        "The entrance to the forest.",
        "0",
        "1"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    form = AreaCreationForm()
    adventure = form.display()

    assert adventure.title == "Forgotten Forest"

def test_blank_area_description_prompts_again(monkeypatch):

    inputs = iter([
        "Forgotten Forest",
        "",
        "An ancient forest.",
        "Forest Entrance",
        "The entrance to the forest.",
        "0",
        "1"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    form = AreaCreationForm()
    adventure = form.display()

    assert adventure.description == "An ancient forest."

def test_blank_scene_name_rejected(monkeypatch):

    inputs = iter([
        "Forgotten Forest",
        "An ancient forest.",
        "",
        "Forest Entrance",
        "The entrance to the forest.",
        "0",
        "1"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    form = AreaCreationForm()
    adventure = form.display()

    assert len(adventure.get_scenes()) == 1
    assert adventure.get_scenes()[0].name == "Forest Entrance"

def test_blank_scene_description_prompts_again(monkeypatch):

    inputs = iter([
        "Forgotten Forest",
        "An ancient forest.",
        "Forest Entrance",
        "",
        "The entrance to the forest.",
        "0",
        "1"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    form = AreaCreationForm()
    adventure = form.display()

    assert adventure.get_scenes()[0].description == "The entrance to the forest."

def test_cannot_finish_without_scenes(monkeypatch):

    inputs = iter([
        "Forgotten Forest",
        "An ancient forest.",
        "0",
        "Forest Entrance",
        "The entrance to the forest.",
        "0",
        "1"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    form = AreaCreationForm()
    adventure = form.display()

    assert len(adventure.get_scenes()) == 1
    assert adventure.starting_scene == adventure.get_scenes()[0]