from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation
from groupdocs.annotation.options import LoadOptions


def load_password_protected_document():
    load_options = LoadOptions()
    load_options.password = "secret"
    with Annotator("protected.docx", load_options) as annotator:
        area = AreaAnnotation()
        area.box = Rectangle(100, 100, 100, 100)
        area.background_color = 65535
        annotator.add(area)
        annotator.save("result.docx")


if __name__ == "__main__":
    load_password_protected_document()