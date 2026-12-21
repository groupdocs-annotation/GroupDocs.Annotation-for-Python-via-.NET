from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Point, Reply, User
from groupdocs.annotation.models.annotation_models import HighlightAnnotation


def annotate_review_round():
    finance = User()
    finance.name = "Amara Osei"
    director = User()
    director.name = "Grace Holloway"

    # Highlight the payment term: text markup points are measured from the page's bottom-left,
    # in the order top-left, top-right, bottom-left, bottom-right
    highlight = HighlightAnnotation()
    highlight.page_number = 0
    highlight.background_color = 0xFFE699
    highlight.points = [Point(80, 711), Point(227, 711), Point(80, 697), Point(227, 697)]
    highlight.message = "45 days is half as long again as our standard 30."
    highlight.user = finance
    highlight.created_on = datetime.now()

    # A reply from a second reviewer starts the thread
    reply = Reply()
    reply.comment = "Agreed. Ask for 30 days."
    reply.user = director
    reply.replied_on = datetime.now()
    highlight.replies = [reply]

    with Annotator("input.pdf") as annotator:
        annotator.add(highlight)
        annotator.save("result.pdf")


if __name__ == "__main__":
    annotate_review_round()