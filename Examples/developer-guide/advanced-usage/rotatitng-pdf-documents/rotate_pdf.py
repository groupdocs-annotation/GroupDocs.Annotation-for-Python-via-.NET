from groupdocs.annotation import Annotator
from groupdocs.annotation.models import RotationDocument


def rotate_pdf():
    with Annotator("annotated_file.pdf") as annotator:
        annotator.process_pages = 1
        annotator.rotation = RotationDocument.ON90
        annotator.save("result.pdf")


if __name__ == "__main__":
    rotate_pdf()