from AdventureManagement.Adventure import Adventure
from AdventureManagement.Scene import Scene
import pytest


def test_adventure_can_add_scene():
    adventure = Adventure("The Forgotten Forest", "A mysterious forest.")

    entrance = Scene("Forest Entrance", "The edge of a dark forest.")

    adventure.add_scene(entrance)

    assert len(adventure.get_scenes()) == 1
    assert adventure.get_scenes()[0] == entrance


def test_scenes_can_connect():
    entrance = Scene("Forest Entrance", "The forest entrance.")
    clearing = Scene("Forest Clearing", "An open clearing.")

    entrance.add_connection(clearing)

    assert clearing in entrance.connections

def test_adventure_sets_starting_scene():
    adventure = Adventure("Test Adventure", "A test.")

    scene = Scene("Entrance", "The entrance.")

    adventure.add_scene(scene)
    adventure.set_starting_scene(scene)

    assert adventure.starting_scene == scene

def test_adventure_rejects_scene_not_in_adventure():
    adventure = Adventure("Test Adventure", "A test.")

    scene = Scene("Entrance", "The entrance.")

    with pytest.raises(ValueError):
        adventure.set_starting_scene(scene)

def test_scene_connection_is_bidirectional():
    scene_a = Scene("Forest", "A forest.")
    scene_b = Scene("Ruins", "Ancient ruins.")

    scene_a.add_connection(scene_b)

    assert scene_b in scene_a.connections
    assert scene_a in scene_b.connections

def test_duplicate_scene_connections_are_prevented():
    scene_a = Scene("Forest", "A forest.")
    scene_b = Scene("Ruins", "Ancient ruins.")

    scene_a.add_connection(scene_b)
    scene_a.add_connection(scene_b)

    assert len(scene_a.connections) == 1
    assert len(scene_b.connections) == 1

def test_scene_cannot_connect_to_itself():
    scene = Scene("Forest", "A forest.")

    with pytest.raises(ValueError):
        scene.add_connection(scene)

def test_scenes_receive_unique_ids():
    scene_a = Scene("Forest", "A forest.")
    scene_b = Scene("Ruins", "Ancient ruins.")

    assert scene_a.scene_id != scene_b.scene_id

def test_adventures_receive_unique_ids():
    adventure_a = Adventure("Forest", "A forest.")
    adventure_b = Adventure("Desert", "A desert.")

    assert adventure_a.area_id != adventure_b.area_id

def test_adventure_serializes_scene_connections():
    adventure = Adventure("Forest", "A forest.")

    forest = Scene("Forest Entrance", "The entrance.")
    ruins = Scene("Ancient Ruins", "Old ruins.")

    adventure.add_scene(forest)
    adventure.add_scene(ruins)
    adventure.set_starting_scene(forest)

    forest.add_connection(ruins)

    result = adventure.to_dict()

    assert result["area_id"] == adventure.area_id
    assert result["starting_scene_id"] == forest.scene_id
    assert result["scenes"][0]["connections"] == [ruins.scene_id]
    assert result["scenes"][1]["connections"] == [forest.scene_id]