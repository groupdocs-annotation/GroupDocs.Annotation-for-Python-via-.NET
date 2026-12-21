from groupdocs.annotation import Annotator
from groupdocs.annotation.options import SaveOptions


def save_page_range():
    # input.pdf has 3 pages
    with Annotator("input.pdf") as annotator:
        # The result holds pages 2 and 3
        save_options = SaveOptions()
        save_options.first_page = 2
        save_options.last_page = 3
        annotator.save("result.pdf", save_options)


if __name__ == "__main__":
    save_page_range()