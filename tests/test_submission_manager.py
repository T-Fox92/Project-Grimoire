import json
import pytest

from SubmissionValidation.ContentSubmission import ContentSubmission
from SubmissionValidation.SubmissionManager import SubmissionManager
from SubmissionValidation.AdventureValidator import AdventureValidator


def test_export_submission_creates_json_file(tmp_path):

    manager = SubmissionManager()
    manager.submission_directory = tmp_path

    submission = ContentSubmission(
        submission_id="SUB-0001",
        content_type="area",
        creator="TestCreator",
        content={"title": "Forgotten Forest"}
    )

    submission.status = "Validated"

    result = manager.export_submission(submission)

    assert result.exists()

    with result.open("r", encoding="utf-8") as file:
        saved_data = json.load(file)

    assert saved_data["submission_id"] == "SUB-0001"
    assert saved_data["content_type"] == "area"
    assert saved_data["content"]["title"] == "Forgotten Forest"

def test_export_rejects_unvalidated_submission(tmp_path):

    manager = SubmissionManager()
    manager.submission_directory = tmp_path

    submission = ContentSubmission(
        "SUB-0002",
        "area",
        "TestCreator",
        {"title": "Unvalidated Area"}
    )

    with pytest.raises(ValueError):
        manager.export_submission(submission)

def test_export_prevents_duplicate_submissions(tmp_path):

    manager = SubmissionManager()
    manager.submission_directory = tmp_path

    submission = ContentSubmission(
        "SUB-0003",
        "area",
        "TestCreator",
        {"title": "Test Area"}
    )

    submission.status = "Validated"

    manager.export_submission(submission)

    with pytest.raises(FileExistsError):
        manager.export_submission(submission)

def test_validate_submission_marks_submission_validated():

    manager = SubmissionManager()
    validator = AdventureValidator()

    submission = ContentSubmission(
        "SUB-0004",
        "area",
        "TestCreator",
        {
            "title": "Forgotten Forest",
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
    )

    errors = manager.validate_submission(submission, validator)

    assert errors == []
    assert submission.status == "Validated"

