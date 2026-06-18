from groupdocs.annotation import Annotator

def get_document_info():
    # Inspect the document without modifying it
    annotator = Annotator("./sample.pdf")
    try:
        info = annotator.document.get_document_info()
        print(f"File type:   {info.file_type.file_format}")
        print(f"Page count:  {info.page_count}")
        print(f"Size (bytes): {info.size}")
    finally:
        annotator.dispose()

if __name__ == "__main__":
    get_document_info()
