from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Point, Reply
from groupdocs.annotation.models.annotation_models import UnderlineAnnotation


def add_underline_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        underline = UnderlineAnnotation()
        underline.created_on = datetime.now()
        underline.font_color = 65535
        underline.background_color = 16761035
        underline.message = "This is underline annotation"
        underline.opacity = 0.7
        underline.page_number = 0
        underline.underline_color = 1422623  # Word and PDF only
        underline.points = [Point(80, 730), Point(240, 730), Point(80, 650), Point(240, 650)]
        underline.replies = [first_reply, second_reply]

        annotator.add(underline)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_underline_annotation()