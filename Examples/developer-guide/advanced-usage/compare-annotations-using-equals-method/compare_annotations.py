from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation


def compare_annotations():
    with Annotator("annotated_file.pdf") as annotator:
        # get() returns the document's own list, which add() extends: copy it to keep this state
        before = list(annotator.get())

        area = AreaAnnotation()
        area.box = Rectangle(100, 100, 100, 100)
        area.background_color = 65535
        area.page_number = 1
        area.message = "Check the delivery dates"
        annotator.add(area)
        annotator.save("result.pdf")

    with Annotator("result.pdf") as annotator:
        for annotation in annotator.get():
            if any(annotation.equals(old) for old in before):
                print(f"{annotation.id}: {type(annotation).__name__} unchanged")
            else:
                print(f"{annotation.id}: {type(annotation).__name__} added")


if __name__ == "__main__":
    compare_annotations()