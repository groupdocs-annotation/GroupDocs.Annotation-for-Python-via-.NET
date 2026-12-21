from groupdocs.annotation import Annotator, FileType
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation
from groupdocs.annotation.options import LoadOptions


def load_stream_with_file_type():
    with open("input.docx", "rb") as stream:
        with Annotator(stream, LoadOptions(FileType.DOCX)) as annotator:
            area = AreaAnnotation()
            area.box = Rectangle(100, 100, 100, 100)
            area.background_color = 65535
            annotator.add(area)
            annotator.save("result.docx")


if __name__ == "__main__":
    load_stream_with_file_type()