import base64

from groupdocs.annotation import Annotator
from groupdocs.annotation.models.annotation_models import ImageAnnotation


def extract_image():
    with Annotator("annotated_file.docx") as annotator:
        for index, annotation in enumerate(annotator.get()):
            if isinstance(annotation, ImageAnnotation):
                # image_data holds the picture as base64, in the format it was added in
                data = base64.b64decode(annotation.image_data)
                extension = "jpg" if data[:3] == b"\xff\xd8\xff" else "png"
                with open(f"extracted_image{index + 1}.{extension}", "wb") as image:
                    image.write(data)


if __name__ == "__main__":
    extract_image()