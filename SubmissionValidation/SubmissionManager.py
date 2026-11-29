import json
from pathlib import Path

from SubmissionValidation.ContentSubmission import ContentSubmission

class SubmissionManager:

    def __init__ (self):
        self.submission_directory = (
            Path (__file__).resolve().parent.parent
            / "pending_submissions"
        )

    # Handles the transition from Draft to Validated
    def validate_submission (self, submission, validator):
        errors = validator.validate_adventure (submission.content)

        if errors:
            return errors

        submission.mark_validated ()
        return []

    
    # Method to handle exporting user submitted content
    def export_submission (self, submission):

        if not isinstance (submission, ContentSubmission):
            raise TypeError ("Invalid content submission.")

        if submission.status != "Validated":
            raise ValueError ("Only validated submissions can be exported.")

        self.submission_directory.mkdir (
            parents = True,
            exist_ok = True
        )

        submission_path = (
            self.submission_directory
            / f"{submission.submission_id}.json"
        )

        if submission_path.exists():
            raise FileExistsError ("This submission already exists.")

        with submission_path.open ("w", encoding = "utf-8") as file:
            json.dump (
                submission.to_dict (),
                file,
                indent = 4
            )

        return submission_path

    