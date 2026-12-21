from groupdocs.annotation import Annotator
from groupdocs.annotation.options import LoadOptions, PreviewOptions


def on_loading(args):
    if args.uri == "https://example.com/images/banner.png":
        with open("banner.png", "rb") as banner:
            args.data = banner.read()  # served locally, nothing is requested
    else:
        args.skipped = True


def serve_local_copy():
    load_options = LoadOptions()
    load_options.external_resource_handler = on_loading
    with Annotator("remote-resources.docx", load_options) as annotator:
        annotator.document.generate_preview(
            PreviewOptions(lambda page_number: open(f"result_{page_number}.png", "wb")))


if __name__ == "__main__":
    serve_local_copy()