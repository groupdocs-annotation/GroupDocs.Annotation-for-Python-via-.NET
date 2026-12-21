from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import ImageAnnotation


def put_image_over_text():
    with Annotator("input.docx") as annotator:
        image = ImageAnnotation()
        image.box = Rectangle(100, 100, 100, 100)
        image.opacity = 0.7
        image.page_number = 0
        image.image_path = "stamp.png"
        image.angle = 100
        image.zindex = 3  # draw the image over the page's text

        annotator.add(image)
        annotator.save("result.docx")


if __name__ == "__main__":
    put_image_over_text()