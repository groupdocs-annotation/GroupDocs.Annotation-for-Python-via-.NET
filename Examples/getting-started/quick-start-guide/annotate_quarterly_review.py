from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Point, Reply, Role, User
from groupdocs.annotation.models.annotation_models import HighlightAnnotation


def annotate_quarterly_review():
    with Annotator("quarterly-review.pdf") as annotator:
        # Step 2: find the line to mark up
        info = annotator.document.get_document_info()
        page, line = next((p, l) for p in info.pages_info for l in p.text_lines if "Hosting costs" in l.text)

        # Step 3: TextLineInfo is measured from the top-left, highlight points from the bottom-left
        left = line.left_indent
        right = line.left_indent + line.width
        top = page.height - line.top_indent
        bottom = page.height - line.top_indent - line.height

        user = User()
        user.id = 1
        user.name = "Grace Holloway"
        user.role = Role.EDITOR

        reply = Reply()
        reply.comment = "Confirmed with finance."
        reply.replied_on = datetime.now()

        highlight = HighlightAnnotation()
        highlight.page_number = page.page_number - 1  # PageInfo is 1-based, annotations are 0-based
        highlight.background_color = 0xFFE699         # 0xRRGGBB
        highlight.opacity = 0.5
        highlight.message = "Check this against the invoice"
        highlight.created_on = datetime.now()
        highlight.user = user
        highlight.points = [Point(left, top), Point(right, top), Point(left, bottom), Point(right, bottom)]
        highlight.replies = [reply]
        annotator.add(highlight)

        # Step 4: save to a new file
        annotator.save("result.pdf")


if __name__ == "__main__":
    annotate_quarterly_review()