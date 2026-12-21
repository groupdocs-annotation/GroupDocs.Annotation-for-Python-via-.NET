from groupdocs.annotation import Annotator
from groupdocs.annotation.models.annotation_models import SearchTextFragment


def add_text_search_annotation():
    with Annotator("input.pdf") as annotator:
        search_text = SearchTextFragment()
        # If the document does not contain this text, nothing is highlighted
        search_text.text = "within 45 days"
        search_text.font_size = 10
        search_text.font_family = "Arial"  # must be installed: on a PDF the engine raises when it is not
        search_text.font_color = 65535
        search_text.background_color = 16761035

        annotator.add(search_text)
        annotator.save("result.pdf")


if __name__ == "__main__":
    add_text_search_annotation()