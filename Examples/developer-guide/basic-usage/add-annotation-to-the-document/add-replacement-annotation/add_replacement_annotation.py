from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Point, Reply
from groupdocs.annotation.models.annotation_models import ReplacementAnnotation


def add_replacement_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        replacement = ReplacementAnnotation()
        replacement.created_on = datetime.now()
        replacement.font_color = 65535  # required: without a font color the save fails
        replacement.message = "This is replacement annotation"
        replacement.opacity = 0.7
        replacement.page_number = 0
        replacement.font_size = 11
        replacement.points = [Point(80, 730), Point(240, 730), Point(80, 650), Point(240, 650)]
        replacement.text_to_replace = "replaced text"
        replacement.replies = [first_reply, second_reply]

        annotator.add(replacement)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_replacement_annotation()