from groupdocs.annotation import Annotator


def get_text_coordinates():
    with Annotator("input.docx") as annotator:
        document_info = annotator.document.get_document_info()
        for page in document_info.pages_info:
            print(f"Page number {page.page_number}, width: {page.width} and height: {page.height}")
            for text_line in page.text_lines:
                print(f"\tText line. '{text_line.text}'")
                print(f"\t\tText width {text_line.width} and height {text_line.height}. "
                      f"Top indent: {text_line.top_indent}, left indent: {text_line.left_indent}")


if __name__ == "__main__":
    get_text_coordinates()