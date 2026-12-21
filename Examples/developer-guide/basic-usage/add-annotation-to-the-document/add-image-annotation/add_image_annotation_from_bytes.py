import base64

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import ImageAnnotation


def add_image_annotation_from_bytes():
    with open("stamp.png", "rb") as image_file:
        image_data = base64.b64encode(image_file.read()).decode("ascii")

    with Annotator("input.docx") as annotator:
        image = ImageAnnotation()
        image.box = Rectangle(100, 100, 100, 100)
        image.page_number = 0
        image.image_data = image_data

        annotator.add(image)
        annotator.save("result.docx")


if __name__ == "__main__":
    add_image_annotation_from_bytes()