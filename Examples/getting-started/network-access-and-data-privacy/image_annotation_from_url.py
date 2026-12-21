from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import ImageAnnotation


def image_annotation_from_url():
    with Annotator("input.pdf") as annotator:
        image = ImageAnnotation()
        image.box = Rectangle(100, 100, 100, 100)
        # downloaded when the annotation is saved
        image.image_path = "https://docs.groupdocs.com/annotation/python-net/_sample_files/getting-started/network-access-and-data-privacy/stamp.png"
        image.page_number = 0
        annotator.add(image)
        annotator.save("result.pdf")


if __name__ == "__main__":
    image_annotation_from_url()