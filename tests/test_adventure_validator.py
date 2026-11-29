from SubmissionValidation.AdventureValidator import AdventureValidator


def test_valid_adventure():
    adventure_data = {
        "title": "Forgotten Forest",
        "description": "An ancient forest.",
        "starting_scene_id": "scene_1",
        "scenes": [
            {
                "scene_id": "scene_1",
                "name": "Forest Entrance",
                "description": "The entrance to the forest.",
                "connections": ["scene_2"]
            },
            {
                "scene_id": "scene_2",
                "name": "Ancient Ruins",
                "description": "Old ruins covered in moss.",
                "connections": ["scene_1"]
            }
        ]
    }

    validator = AdventureValidator()

    assert validator.validate_adventure(adventure_data) == []


def test_adventure_requires_starting_scene():
    adventure_data = {
        "title": "Forgotten Forest",
        "description": "An ancient forest.",
        "starting_scene_id": None,
        "scenes": [
            {
                "scene_id": "scene_1",
                "name": "Forest Entrance",
                "description": "The entrance to the forest.",
                "connections": []
            }
        ]
    }

    validator = AdventureValidator()
    errors = validator.validate_adventure(adventure_data)

    assert "A starting scene must be selected." in errors


def test_adventure_requires_scenes():
    adventure_data = {
        "title": "Forgotten Forest",
        "description": "An ancient forest.",
        "starting_scene_id": None,
        "scenes": []
    }

    validator = AdventureValidator()
    errors = validator.validate_adventure(adventure_data)

    assert "An adventure must contain at least one scene." in errors


def test_missing_title():
    validator = AdventureValidator()

    adventure_data = {
        "title": "",
        "description": "An ancient forest.",
        "starting_scene_id": "scene_1",
        "scenes": [
            {
                "scene_id": "scene_1",
                "name": "Forest Entrance",
                "description": "The entrance to the forest.",
                "connections": []
            }
        ]
    }

    errors = validator.validate_adventure(adventure_data)

    assert "Adventure title is required." in errors


def test_missing_description():
    validator = AdventureValidator()

    adventure_data = {
        "title": "Forgotten Forest",
        "description": "",
        "starting_scene_id": "scene_1",
        "scenes": [
            {
                "scene_id": "scene_1",
                "name": "Forest Entrance",
                "description": "The entrance to the forest.",
                "connections": []
            }
        ]
    }

    errors = validator.validate_adventure(adventure_data)

    assert "Adventure description is required." in errors
