from groupdocs.annotation import Annotator


def read_page_text():
    with Annotator("service-agreement.docx") as annotator:
        info = annotator.document.get_document_info()
        for page in info.pages_info:
            for line in page.text_lines:
                print(page.page_number, line.left_indent, line.top_indent, line.width, line.height, line.text)


if __name__ == "__main__":
    read_page_text()