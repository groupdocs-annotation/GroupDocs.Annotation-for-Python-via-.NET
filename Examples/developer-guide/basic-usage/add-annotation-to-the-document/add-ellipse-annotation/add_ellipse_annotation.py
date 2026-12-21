from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import PenStyle, Rectangle, Reply
from groupdocs.annotation.models.annotation_models import EllipseAnnotation


def add_ellipse_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        ellipse = EllipseAnnotation()
        ellipse.background_color = 65535
        ellipse.box = Rectangle(100, 100, 100, 100)
        ellipse.created_on = datetime.now()
        ellipse.message = "This is ellipse annotation"
        ellipse.opacity = 0.7
        ellipse.page_number = 0
        ellipse.pen_color = 65535
        ellipse.pen_style = PenStyle.DOT
        ellipse.pen_width = 3
        ellipse.replies = [first_reply, second_reply]

        annotator.add(ellipse)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_ellipse_annotation()