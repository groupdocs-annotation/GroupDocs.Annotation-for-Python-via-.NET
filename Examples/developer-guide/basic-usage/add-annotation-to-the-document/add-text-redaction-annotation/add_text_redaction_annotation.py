from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Point, Reply
from groupdocs.annotation.models.annotation_models import TextRedactionAnnotation


def add_text_redaction_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        text_redaction = TextRedactionAnnotation()
        text_redaction.created_on = datetime.now()
        text_redaction.message = "This is text redaction annotation"
        text_redaction.font_color = 16761035
        text_redaction.page_number = 0
        text_redaction.points = [Point(80, 730), Point(240, 730), Point(80, 650), Point(240, 650)]
        text_redaction.replies = [first_reply, second_reply]

        annotator.add(text_redaction)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_text_redaction_annotation()