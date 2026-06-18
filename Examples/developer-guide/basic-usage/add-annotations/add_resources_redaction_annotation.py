from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import ResourcesRedactionAnnotation

def add_resources_redaction_annotation():
    annotator = Annotator("./sample.pdf")
    try:
        redaction = ResourcesRedactionAnnotation()
        redaction.box = Rectangle(100, 100, 200, 80)
        redaction.page_number = 0
        redaction.message = "This is a resources redaction annotation"
        annotator.add(redaction)
        annotator.save(file_path="./output.pdf")
    finally:
        annotator.dispose()

    print("Resources redaction annotation added. Output saved to ./output.pdf.")

if __name__ == "__main__":
    add_resources_redaction_annotation()
