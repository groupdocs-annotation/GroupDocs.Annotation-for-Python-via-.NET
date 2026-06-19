import os

from groupdocs.annotation import Annotator

def get_document_info():
    # Inspect the document without modifying it
    annotator = Annotator("./sample.pdf")
    try:
        info = annotator.document.get_document_info()
        # info.file_type may be None depending on the runtime; fall back to the
        # file extension so the example always reports a format.
        if info.file_type is not None:
            file_format = info.file_type.file_format
        else:
            file_format = os.path.splitext("sample.pdf")[1].lstrip(".").upper()
        print(f"File type:    {file_format}")
        print(f"Page count:   {info.page_count}")
        print(f"Size (bytes): {info.size}")
    finally:
        annotator.dispose()

if __name__ == "__main__":
    get_document_info()
