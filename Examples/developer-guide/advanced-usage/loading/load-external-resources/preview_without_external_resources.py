from groupdocs.annotation import Annotator
from groupdocs.annotation.options import PreviewFormats, PreviewOptions


def preview_without_external_resources():
    with Annotator("remote-resources.docx") as annotator:
        preview_options = PreviewOptions(lambda page_number: open(f"result_{page_number}.png", "wb"))
        preview_options.preview_format = PreviewFormats.PNG
        annotator.document.generate_preview(preview_options)  # linked pictures are empty placeholders


if __name__ == "__main__":
    preview_without_external_resources()