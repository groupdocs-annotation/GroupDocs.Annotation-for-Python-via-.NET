from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import PenStyle, Rectangle, Reply
from groupdocs.annotation.models.annotation_models import ArrowAnnotation


def add_arrow_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        arrow = ArrowAnnotation()
        arrow.box = Rectangle(100, 100, 100, 100)
        arrow.created_on = datetime.now()
        arrow.message = "This is arrow annotation"
        arrow.opacity = 0.7
        arrow.page_number = 0
        arrow.pen_color = 65535
        arrow.pen_style = PenStyle.DOT
        arrow.pen_width = 3
        arrow.replies = [first_reply, second_reply]

        annotator.add(arrow)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_arrow_annotation()