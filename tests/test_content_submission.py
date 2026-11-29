from SubmissionValidation.ContentSubmission import ContentSubmission

def test_content_submission_to_dict():
    submission = ContentSubmission(
        submission_id="SUB-0001",
        content_type="area",
        creator="ExampleCreator",
        content={"title": "Forgotten Forest"}
    )

    result = submission.to_dict()

    assert result["submission_id"] == "SUB-0001"
    assert result["content_type"] == "area"
    assert result["creator"] == "ExampleCreator"
    assert result["target_area_id"] is None
    assert result["status"] == "Draft"
    assert result["content"]["title"] == "Forgotten Forest"

def test_content_submission_can_be_marked_validated():

    submission = ContentSubmission(
        "SUB-0001",
        "area",
        "TestCreator",
        {"title": "Test Area"}
    )

    submission.mark_validated()

    assert submission.status == "Validated"