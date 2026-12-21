from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle, Reply, User
from groupdocs.annotation.models.annotation_models import AreaAnnotation


def add_replies_to_annotation():
    with Annotator("input.pdf") as annotator:
        lena = User()
        lena.id = 1
        lena.name = "Lena Park"
        lena.email = "lena.park@harborlane.example"
        amara = User()
        amara.id = 2
        amara.name = "Amara Osei"
        amara.email = "amara.osei@harborlane.example"

        first_reply = Reply()
        first_reply.id = 1
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        first_reply.user = lena
        second_reply = Reply()
        second_reply.id = 2
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()
        second_reply.user = amara

        area = AreaAnnotation()
        area.box = Rectangle(100, 100, 100, 100)
        area.created_on = datetime.now()
        area.message = "This is an area annotation"
        area.page_number = 0
        area.replies = [first_reply, second_reply]

        annotator.add(area)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_replies_to_annotation()