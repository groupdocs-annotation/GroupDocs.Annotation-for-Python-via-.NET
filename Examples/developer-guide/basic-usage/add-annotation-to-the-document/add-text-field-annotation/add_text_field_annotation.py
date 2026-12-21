from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import HorizontalAlignment, PenStyle, Rectangle, Reply
from groupdocs.annotation.models.annotation_models import TextFieldAnnotation


def add_text_field_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        text_field = TextFieldAnnotation()
        text_field.background_color = 65535
        text_field.box = Rectangle(100, 100, 100, 100)
        text_field.created_on = datetime.now()
        text_field.text = "Some text"
        text_field.font_color = 65535
        text_field.font_size = 12
        text_field.message = "This is text field annotation"
        text_field.opacity = 0.7
        text_field.page_number = 0
        text_field.pen_style = PenStyle.DOT
        text_field.pen_width = 3
        text_field.font_family = "Arial"
        text_field.text_horizontal_alignment = HorizontalAlignment.CENTER
        text_field.replies = [first_reply, second_reply]

        annotator.add(text_field)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_text_field_annotation()