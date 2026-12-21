from groupdocs.annotation import Annotator
from groupdocs.annotation.options import LoadOptions


def allow_trusted_locations():
    load_options = LoadOptions()
    load_options.whitelisted_resources = ["cdn.example.com", "https://intranet.example.com/images/"]
    with Annotator("input.html", load_options) as annotator:
        annotator.save("result.html")  # only resources from the two trusted locations are loaded


if __name__ == "__main__":
    allow_trusted_locations()