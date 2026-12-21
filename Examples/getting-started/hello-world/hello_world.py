from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation


def hello_world():
    # A yellow rectangle with a comment, around the payment clause on the first page
    area = AreaAnnotation()
    area.box = Rectangle(72, 88, 170, 90)  # x, y, width, height in points, from the page's top-left
    area.background_color = 0xFFFF00       # 0xRRGGBB
    area.opacity = 0.3
    area.page_number = 0                   # pages count from 0
    area.message = "Ask for 30 days, not 45."

    # Open the document, add the annotation and save the result to a new file
    with Annotator("input.pdf") as annotator:
        annotator.add(area)
        annotator.save("result.pdf")

    print("Annotation added. The result is result.pdf.")


if __name__ == "__main__":
    hello_world()