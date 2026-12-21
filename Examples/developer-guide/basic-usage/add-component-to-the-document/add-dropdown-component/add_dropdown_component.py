from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import PenStyle, Rectangle, Reply
from groupdocs.annotation.models.format_specific_components.pdf import DropdownComponent


def add_dropdown_component():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        dropdown = DropdownComponent()
        dropdown.options = ["Item1", "Item2", "Item3"]
        dropdown.selected_option = None
        dropdown.placeholder = "Choose option"
        dropdown.box = Rectangle(100, 100, 100, 100)
        dropdown.created_on = datetime.now()
        dropdown.message = "This is dropdown component"
        dropdown.page_number = 0
        dropdown.pen_color = 65535
        dropdown.pen_style = PenStyle.DOT
        dropdown.pen_width = 3
        dropdown.replies = [first_reply, second_reply]

        annotator.add(dropdown)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_dropdown_component()