from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle, Reply
from groupdocs.annotation.models.annotation_models import ResourcesRedactionAnnotation


def add_resource_redaction_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        resources_redaction = ResourcesRedactionAnnotation()
        resources_redaction.box = Rectangle(100, 100, 100, 100)
        resources_redaction.created_on = datetime.now()
        resources_redaction.message = "This is resources redaction annotation"
        resources_redaction.page_number = 0
        resources_redaction.replies = [first_reply, second_reply]

        annotator.add(resources_redaction)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_resource_redaction_annotation()