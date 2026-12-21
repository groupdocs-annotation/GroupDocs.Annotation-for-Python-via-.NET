from groupdocs.annotation import Annotator
from groupdocs.annotation.options import PreviewFormats, PreviewOptions


def generate_preview_without_comments():
    with open("input.doc", "rb") as stream:
        with Annotator(stream) as annotator:
            preview_options = PreviewOptions(lambda page_number: open(f"result{page_number}.png", "wb"))
            preview_options.preview_format = PreviewFormats.PNG
            preview_options.render_comments = False
            annotator.document.generate_preview(preview_options)


if __name__ == "__main__":
    generate_preview_without_comments()