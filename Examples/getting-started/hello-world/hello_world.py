from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation
from groupdocs.pydrawing import Color

def hello_world():
    # Open the document, add a single area annotation, and save the result
    annotator = Annotator("./sample.pdf")
    try:
        area = AreaAnnotation()
        # Box position and size, in document points: x, y, width, height
        area.box = Rectangle(100, 100, 100, 100)
        # Colors are packed ARGB integers, not Color objects
        area.background_color = Color.yellow.to_argb()
        area.message = "Welcome to GroupDocs.Annotation!"
        annotator.add(area)
        annotator.save(file_path="./output.pdf")
    finally:
        annotator.dispose()

    print("Annotation added successfully. Output saved to ./output.pdf.")

if __name__ == "__main__":
    hello_world()
