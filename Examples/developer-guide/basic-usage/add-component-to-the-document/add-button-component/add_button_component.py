from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import BorderStyle, Rectangle, Reply
from groupdocs.annotation.models.format_specific_components.pdf import ButtonComponent


def add_button_component():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        button = ButtonComponent()
        button.created_on = datetime.now()
        button.style = BorderStyle.DASHED
        button.message = "This is button component"
        button.border_color = 1422623
        button.pen_color = 14527697
        button.button_color = 10832612
        button.page_number = 0
        button.border_width = 12
        button.box = Rectangle(100, 300, 90, 30)
        button.replies = [first_reply, second_reply]

        annotator.add(button)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_button_component()