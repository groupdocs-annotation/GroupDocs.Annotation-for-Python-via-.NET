import os

from groupdocs.annotation import Annotator
from groupdocs.annotation.options import LoadOptions, PreviewOptions


def load_custom_fonts():
    load_options = LoadOptions()
    load_options.font_directories = [os.path.abspath("fonts")]  # the folders with your fonts

    with open("input.pdf", "rb") as stream:
        with Annotator(stream, load_options) as annotator:
            preview_options = PreviewOptions(lambda page_number: open(f"result_{page_number}.png", "wb"))
            annotator.document.generate_preview(preview_options)


if __name__ == "__main__":
    load_custom_fonts()