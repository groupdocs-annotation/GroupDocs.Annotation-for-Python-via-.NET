from groupdocs.annotation import Annotator, FileType
from groupdocs.annotation.options import LoadOptions


def load_protected_stream_with_file_type():
    load_options = LoadOptions(FileType.DOCX)
    load_options.password = "secret"
    with open("protected.docx", "rb") as stream:
        with Annotator(stream, load_options) as annotator:
            print(f"Pages: {annotator.document.get_document_info().page_count}")


if __name__ == "__main__":
    load_protected_stream_with_file_type()