from groupdocs.annotation import Annotator
from groupdocs.annotation.options import LoadOptions


def load_all_external_resources():
    load_options = LoadOptions()
    load_options.skip_external_resources = False
    with Annotator("input.eml", load_options) as annotator:
        annotator.save("result.eml")


if __name__ == "__main__":
    load_all_external_resources()