from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import PointAnnotation

def add_point_annotation():
    annotator = Annotator("./sample.pdf")
    try:
        point = PointAnnotation()
        point.box = Rectangle(100, 100, 0, 0)   # a point is positioned by its box origin
        point.page_number = 0
        point.message = "This is a point annotation"
        annotator.add(point)
        annotator.save(file_path="./output.pdf")
    finally:
        annotator.dispose()

    print("Point annotation added. Output saved to ./output.pdf.")

if __name__ == "__main__":
    add_point_annotation()
