from groupdocs.annotation import Annotator
from groupdocs.annotation.options import PreviewOptions


def set_preview_resolution():
    with Annotator("input.pdf") as annotator:
        preview_options = PreviewOptions(lambda page_number: open(f"result_{page_number}.png", "wb"))
        preview_options.resolution = 144  # set the resolution
        annotator.document.generate_preview(preview_options)


if __name__ == "__main__":
    set_preview_resolution()