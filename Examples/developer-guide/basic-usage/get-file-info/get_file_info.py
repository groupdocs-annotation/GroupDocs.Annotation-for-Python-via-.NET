from groupdocs.annotation import Annotator


def get_file_info():
    with Annotator("input.docx") as annotator:
        info = annotator.document.get_document_info()
        width = info.pages_info[0].width
        height = info.pages_info[0].height
        print(f"File type: {info.file_type}")
        print(f"Number of pages: {info.page_count}")
        print(f"Document size: {info.size} bytes")
        print(f"First page: {width} x {height}")


if __name__ == "__main__":
    get_file_info()