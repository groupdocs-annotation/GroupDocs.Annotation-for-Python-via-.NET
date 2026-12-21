from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import PenStyle, Rectangle, Reply
from groupdocs.annotation.models.annotation_models import DistanceAnnotation


def add_distance_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        distance = DistanceAnnotation()
        distance.box = Rectangle(200, 150, 200, 30)
        distance.created_on = datetime.now()
        distance.message = "This is distance annotation"
        distance.opacity = 0.7
        distance.page_number = 0
        distance.pen_color = 65535
        distance.pen_style = PenStyle.DOT
        distance.pen_width = 3
        distance.replies = [first_reply, second_reply]

        annotator.add(distance)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_distance_annotation()