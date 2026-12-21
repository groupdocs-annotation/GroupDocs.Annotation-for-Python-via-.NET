from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import ImageAnnotation


def add_image_annotation():
    with Annotator("input.pdf") as annotator:
        image = ImageAnnotation()
        image.box = Rectangle(100, 100, 100, 100)
        image.opacity = 0.7
        image.page_number = 0
        image.image_path = "stamp.png"
        image.angle = 100

        annotator.add(image)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_image_annotation()