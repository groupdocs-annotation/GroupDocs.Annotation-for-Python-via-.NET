from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Point, Reply
from groupdocs.annotation.models.annotation_models import LinkAnnotation


def add_link_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        link = LinkAnnotation()
        link.url = "https://www.groupdocs.com/"
        link.created_on = datetime.now()
        link.message = "This is link annotation"
        link.background_color = 65535
        link.page_number = 0
        link.points = [Point(80, 730), Point(240, 730), Point(80, 650), Point(240, 650)]
        link.replies = [first_reply, second_reply]

        annotator.add(link)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_link_annotation()