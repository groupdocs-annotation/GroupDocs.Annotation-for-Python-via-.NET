from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import ImageAnnotation

def add_image_annotation():
    annotator = Annotator("./sample.pdf")
    try:
        image = ImageAnnotation()
        image.box = Rectangle(100, 100, 100, 100)
        image.image_path = "./stamp.png"
        image.opacity = 0.9
        image.angle = 0.0
        image.page_number = 0
        image.message = "This is an image annotation"
        annotator.add(image)
        annotator.save(file_path="./output.pdf")
    finally:
        annotator.dispose()

    print("Image annotation added. Output saved to ./output.pdf.")

if __name__ == "__main__":
    add_image_annotation()
