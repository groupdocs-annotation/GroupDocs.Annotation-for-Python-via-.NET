from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle, PenStyle
from groupdocs.annotation.models.annotation_models import AreaAnnotation
from groupdocs.pydrawing import Color

def add_area_annotation():
    annotator = Annotator("./sample.pdf")
    try:
        area = AreaAnnotation()
        area.box = Rectangle(100, 100, 100, 100)   # x, y, width, height
        area.background_color = Color.yellow.to_argb()
        area.pen_color = Color.red.to_argb()
        area.pen_width = 3
        area.pen_style = PenStyle.SOLID
        area.opacity = 0.7
        area.page_number = 0
        area.message = "This is an area annotation"
        annotator.add(area)
        annotator.save(file_path="./output.pdf")
    finally:
        annotator.dispose()

    print("Area annotation added. Output saved to ./output.pdf.")

if __name__ == "__main__":
    add_area_annotation()
