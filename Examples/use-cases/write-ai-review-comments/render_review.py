from groupdocs.annotation import Annotator
from groupdocs.annotation.options import PreviewFormats, PreviewOptions


def render_review():
    with Annotator("service-agreement.reviewed.docx") as annotator:
        preview_options = PreviewOptions(lambda page_number: open(f"page_{page_number}.png", "wb"))
        preview_options.preview_format = PreviewFormats.PNG
        preview_options.render_annotations = True
        annotator.document.generate_preview(preview_options)


if __name__ == "__main__":
    render_review()