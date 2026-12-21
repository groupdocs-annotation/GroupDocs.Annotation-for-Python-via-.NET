from groupdocs.annotation import Annotator
from groupdocs.annotation.options import AnnotationType, SaveOptions


def save_annotation_types():
    # input.pdf already contains annotations of several types
    with Annotator("input.pdf") as annotator:
        save_options = SaveOptions()
        save_options.annotation_types = AnnotationType.ELLIPSE | AnnotationType.WATERMARK
        annotator.save("result.pdf", save_options)


if __name__ == "__main__":
    save_annotation_types()