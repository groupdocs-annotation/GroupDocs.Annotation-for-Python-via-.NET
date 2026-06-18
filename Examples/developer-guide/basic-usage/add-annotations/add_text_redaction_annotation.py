from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Point
from groupdocs.annotation.models.annotation_models import TextRedactionAnnotation
from groupdocs.pydrawing import Color

def add_text_redaction_annotation():
    annotator = Annotator("./sample.pdf")
    try:
        redaction = TextRedactionAnnotation()
        redaction.points = [
            Point(80, 600), Point(300, 600),
            Point(80, 575), Point(300, 575),
        ]
        redaction.font_color = Color.black.to_argb()
        redaction.page_number = 0
        redaction.message = "This is a text redaction annotation"
        annotator.add(redaction)
        annotator.save(file_path="./output.pdf")
    finally:
        annotator.dispose()

    print("Text redaction annotation added. Output saved to ./output.pdf.")

if __name__ == "__main__":
    add_text_redaction_annotation()
