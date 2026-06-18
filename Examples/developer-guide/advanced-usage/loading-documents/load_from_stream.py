from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation
from groupdocs.pydrawing import Color

def load_from_stream():
    # Load a document from an open binary stream
    with open("./sample.pdf", "rb") as stream:
        annotator = Annotator(document=stream)
        try:
            area = AreaAnnotation()
            area.box = Rectangle(100, 100, 100, 100)
            area.background_color = Color.yellow.to_argb()
            area.page_number = 0
            area.message = "Loaded from stream"
            annotator.add(area)
            annotator.save(file_path="./output.pdf")
        finally:
            annotator.dispose()

    print("Document loaded from stream and annotated. Output saved to ./output.pdf.")

if __name__ == "__main__":
    load_from_stream()
