from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Point, Reply
from groupdocs.annotation.models.annotation_models import HighlightAnnotation


def add_highlight_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        highlight = HighlightAnnotation()
        highlight.background_color = 65535
        highlight.created_on = datetime.now()
        highlight.font_color = 0
        highlight.message = "This is highlight annotation"
        highlight.opacity = 0.5
        highlight.page_number = 0
        highlight.points = [Point(80, 730), Point(240, 730), Point(80, 650), Point(240, 650)]
        highlight.replies = [first_reply, second_reply]

        annotator.add(highlight)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_highlight_annotation()