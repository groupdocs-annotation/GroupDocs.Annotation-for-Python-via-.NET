from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import PenStyle, Rectangle, Reply
from groupdocs.annotation.models.annotation_models import AreaAnnotation


def add_area_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        area = AreaAnnotation()
        area.background_color = 65535
        area.box = Rectangle(100, 100, 100, 100)
        area.created_on = datetime.now()
        area.message = "This is area annotation"
        area.opacity = 0.7
        area.page_number = 0
        area.pen_color = 65535
        area.pen_style = PenStyle.DOT
        area.pen_width = 3
        area.replies = [first_reply, second_reply]

        annotator.add(area)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_area_annotation()