from groupdocs.annotation import Annotator
from groupdocs.annotation.options import LoadOptions


def load_version():
    load_options = LoadOptions()
    load_options.version = "CUSTOM_VERSION"
    with Annotator("result.pdf", load_options) as annotator:
        annotator.save("result_loaded.pdf")


if __name__ == "__main__":
    load_version()