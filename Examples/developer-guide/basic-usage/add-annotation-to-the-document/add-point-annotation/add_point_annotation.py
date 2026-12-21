from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle, Reply
from groupdocs.annotation.models.annotation_models import PointAnnotation


def add_point_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        point = PointAnnotation()
        point.box = Rectangle(100, 100, 0, 0)
        point.created_on = datetime.now()
        point.message = "This is point annotation"
        point.page_number = 0
        point.replies = [first_reply, second_reply]

        annotator.add(point)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_point_annotation()