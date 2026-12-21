from groupdocs.annotation import Annotator
from groupdocs.annotation.options import PreviewFormats, PreviewOptions


def create_page_stream(page_number):
    return open(f"result_{page_number}.png", "wb")


def release_page_stream(page_number, stream):
    # Called when a page is written: the stream is the one create_page_stream returned
    print(f"Releasing memory for page: {page_number}")
    stream.close()


def generate_preview_with_release():
    with Annotator("input.pdf") as annotator:
        preview_options = PreviewOptions(create_page_stream, release_page_stream)
        preview_options.preview_format = PreviewFormats.PNG
        preview_options.page_numbers = [1, 2, 3]
        preview_options.height = 100
        preview_options.width = 80
        annotator.document.generate_preview(preview_options)


if __name__ == "__main__":
    generate_preview_with_release()