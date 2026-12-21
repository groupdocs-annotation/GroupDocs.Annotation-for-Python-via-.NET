from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import BoxStyle, Rectangle, Reply
from groupdocs.annotation.models.format_specific_components.pdf import CheckBoxComponent


def add_checkbox_component():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        checkbox = CheckBoxComponent()
        checkbox.checked = True
        checkbox.box = Rectangle(100, 100, 100, 100)
        checkbox.pen_color = 65535
        checkbox.style = BoxStyle.STAR
        checkbox.replies = [first_reply, second_reply]

        annotator.add(checkbox)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_checkbox_component()