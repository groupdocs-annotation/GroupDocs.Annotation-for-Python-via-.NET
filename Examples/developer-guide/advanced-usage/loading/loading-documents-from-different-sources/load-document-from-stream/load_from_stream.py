from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation


def load_from_stream():
    with open("input.pdf", "rb") as document_stream:
        with Annotator(document_stream) as annotator:
            area = AreaAnnotation()
            area.box = Rectangle(100, 100, 100, 100)
            area.background_color = 65535
            annotator.add(area)
            annotator.save("result.pdf")


if __name__ == "__main__":
    load_from_stream()