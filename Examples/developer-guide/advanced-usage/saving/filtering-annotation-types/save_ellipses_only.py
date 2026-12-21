from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation, EllipseAnnotation
from groupdocs.annotation.options import AnnotationType, SaveOptions


def save_ellipses_only():
    with Annotator("input.pdf") as annotator:
        area = AreaAnnotation()
        area.box = Rectangle(100, 100, 100, 100)
        area.background_color = 65535
        area.page_number = 1
        ellipse = EllipseAnnotation()
        ellipse.box = Rectangle(100, 100, 100, 100)
        ellipse.background_color = 123456
        ellipse.page_number = 1
        annotator.add([area, ellipse])

        # The result keeps only the ellipse annotations
        save_options = SaveOptions()
        save_options.annotation_types = AnnotationType.ELLIPSE
        annotator.save("result.pdf", save_options)


if __name__ == "__main__":
    save_ellipses_only()