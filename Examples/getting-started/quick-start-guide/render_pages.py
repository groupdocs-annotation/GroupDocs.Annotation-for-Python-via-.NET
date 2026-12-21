from groupdocs.annotation import Annotator
from groupdocs.annotation.options import PreviewFormats, PreviewOptions


def render_pages():
    with Annotator("result.pdf") as annotator:
        preview_options = PreviewOptions(lambda page_number: open(f"page_{page_number}.png", "wb"))
        preview_options.preview_format = PreviewFormats.PNG
        preview_options.page_numbers = [1, 2]       # 1-based
        preview_options.render_annotations = True   # False renders the clean page
        preview_options.resolution = 144
        annotator.document.generate_preview(preview_options)


if __name__ == "__main__":
    render_pages()