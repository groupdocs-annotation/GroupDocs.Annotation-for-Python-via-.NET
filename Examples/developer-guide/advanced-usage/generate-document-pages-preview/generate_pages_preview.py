from groupdocs.annotation import Annotator
from groupdocs.annotation.options import PreviewFormats, PreviewOptions


def generate_pages_preview():
    with Annotator("input.pdf") as annotator:
        preview_options = PreviewOptions(lambda page_number: open(f"result_{page_number}.png", "wb"))
        preview_options.preview_format = PreviewFormats.PNG
        preview_options.page_numbers = [1, 2, 3]
        annotator.document.generate_preview(preview_options)


if __name__ == "__main__":
    generate_pages_preview()