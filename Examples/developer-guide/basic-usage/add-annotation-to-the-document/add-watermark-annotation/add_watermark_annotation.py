from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import HorizontalAlignment, Rectangle, Reply, VerticalAlignment
from groupdocs.annotation.models.annotation_models import WatermarkAnnotation


def add_watermark_annotation():
    with Annotator("input.pdf") as annotator:
        first_reply = Reply()
        first_reply.comment = "First comment"
        first_reply.replied_on = datetime.now()
        second_reply = Reply()
        second_reply.comment = "Second comment"
        second_reply.replied_on = datetime.now()

        watermark = WatermarkAnnotation()
        watermark.angle = 75
        watermark.box = Rectangle(200, 200, 100, 50)
        watermark.created_on = datetime.now()
        watermark.text = "Watermark"
        watermark.font_color = 65535
        watermark.font_size = 12
        watermark.message = "This is watermark annotation"
        watermark.opacity = 0.7
        watermark.auto_scale = True
        watermark.horizontal_alignment = HorizontalAlignment.CENTER
        watermark.vertical_alignment = VerticalAlignment.CENTER
        watermark.replies = [first_reply, second_reply]

        annotator.add(watermark)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_watermark_annotation()