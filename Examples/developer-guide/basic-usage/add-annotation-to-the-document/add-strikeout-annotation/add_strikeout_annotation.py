from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Point, Reply
from groupdocs.annotation.models.annotation_models import StrikeoutAnnotation


def add_strikeout_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        strikeout = StrikeoutAnnotation()
        strikeout.created_on = datetime.now()
        strikeout.font_color = 65535
        strikeout.background_color = 16761035
        strikeout.message = "This is strikeout annotation"
        strikeout.opacity = 0.7
        strikeout.page_number = 0
        strikeout.points = [Point(80, 730), Point(240, 730), Point(80, 650), Point(240, 650)]
        strikeout.replies = [first_reply, second_reply]

        annotator.add(strikeout)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_strikeout_annotation()