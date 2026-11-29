from datetime import datetime


class ContentSubmission:

    def __init__ (
      self,
      submission_id,
      content_type,
      creator,
      content,
      target_area_id = None      
    ):

        self.submission_id = submission_id
        self.content_type = content_type
        self.creator = creator
        self.content = content
        self.target_area_id = target_area_id
        self.created_at = datetime.now ().isoformat (timespec = "minutes")
        self.status = "Draft"

    def to_dict (self):
        return {
            "submission_id": self.submission_id,
            "content_type": self.content_type,
            "creator": self.creator,
            "target_area_id": self.target_area_id,
            "created_at": self.created_at,
            "status": self.status,
            "content": self.content
        }

    def mark_validated (self):
        self.status = "Validated"

    