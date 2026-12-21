from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Point, Reply, Role, User
from groupdocs.annotation.models.annotation_models import HighlightAnnotation

# What the model answered: a verbatim quote, a comment and a severity
FINDINGS = [{
    "quote": "Invoices are payable within 45 days of delivery",
    "comment": "Payment within 45 days is 15 days longer than our standard 30 days. "
               "Accept it only together with the volume prices in clause 4.",
    "severity": "medium",
}]
COLORS = {"high": 0xFF8080, "medium": 0xFFE699, "low": 0x9DC3E6}


def normalise(text):
    for fancy, plain in (("\u2018", "'"), ("\u2019", "'"), ("\u201c", '"'), ("\u201d", '"'),
                         ("\u2013", "-"), ("\u00a0", " ")):
        text = text.replace(fancy, plain)
    return " ".join(text.split())


def find_quote(info, quote):
    """The page and line holding the quote, the quote's x offset and its width; None if not on one line."""
    quote = normalise(quote)
    for page in info.pages_info:
        for line in page.text_lines:
            text = normalise(line.text)
            if quote in text:
                per_char = line.width / len(text)
                return page, line, line.left_indent + per_char * text.index(quote), per_char * len(quote)
    return None


def reviewer():
    user = User()
    user.id = 1
    user.name = "AI reviewer"
    user.role = Role.EDITOR
    return user


def write_review_comment():
    with Annotator("service-agreement.docx") as annotator:
        info = annotator.document.get_document_info()
        for finding in FINDINGS:
            found = find_quote(info, finding["quote"])
            if found is None:
                print("Not anchored:", finding["quote"])
                continue
            page, line, x, width = found
            # TextLineInfo is top-based; text markup points are bottom-based
            top = page.height - line.top_indent
            bottom = page.height - line.top_indent - line.height

            reply = Reply()
            reply.comment = "Severity: %s. Reply to accept or reject this remark." % finding["severity"]
            reply.replied_on = datetime.now()
            reply.user = reviewer()

            highlight = HighlightAnnotation()
            highlight.page_number = page.page_number - 1  # PageInfo counts from 1, annotations from 0
            highlight.background_color = COLORS[finding["severity"]]
            highlight.opacity = 0.5
            highlight.message = finding["comment"]
            highlight.created_on = datetime.now()
            highlight.user = reviewer()
            highlight.points = [Point(x, top), Point(x + width, top), Point(x, bottom), Point(x + width, bottom)]
            highlight.replies = [reply]
            annotator.add(highlight)
        annotator.save("service-agreement.reviewed.docx")


if __name__ == "__main__":
    write_review_comment()