from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation
from groupdocs.annotation.options import SaveOptions


def save_version():
    with Annotator("input.pdf") as annotator:
        area = AreaAnnotation()
        area.box = Rectangle(100, 100, 100, 100)
        annotator.update(area)

        save_options = SaveOptions()
        save_options.version = "CUSTOM_VERSION"
        annotator.save("result.pdf", save_options)


if __name__ == "__main__":
    save_version()