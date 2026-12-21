from groupdocs.annotation import Annotator, FileType
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation
from groupdocs.annotation.options import LoadOptions


def load_file_with_wrong_extension():
    # A Word document saved with the .pdf extension
    load_options = LoadOptions()
    load_options.file_type = FileType.DOCX
    with Annotator("word-document.pdf", load_options) as annotator:
        area = AreaAnnotation()
        area.box = Rectangle(100, 100, 100, 100)
        area.page_number = 0
        annotator.add(area)
        annotator.save("result.docx")


if __name__ == "__main__":
    load_file_with_wrong_extension()