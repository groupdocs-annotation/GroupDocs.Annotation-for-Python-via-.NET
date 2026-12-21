from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Point, Reply
from groupdocs.annotation.models.annotation_models import SquigglyAnnotation


def add_squiggly_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        squiggly = SquigglyAnnotation()
        squiggly.created_on = datetime.now()
        squiggly.font_color = 65535
        squiggly.background_color = 16761035
        squiggly.message = "This is squiggly annotation"
        squiggly.opacity = 0.7
        squiggly.page_number = 0
        squiggly.squiggly_color = 1422623  # Word and PDF only
        squiggly.points = [Point(80, 730), Point(240, 730), Point(80, 650), Point(240, 650)]
        squiggly.replies = [first_reply, second_reply]

        annotator.add(squiggly)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_squiggly_annotation()