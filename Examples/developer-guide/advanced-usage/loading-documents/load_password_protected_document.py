from groupdocs.annotation import Annotator
from groupdocs.annotation.options import LoadOptions
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation
from groupdocs.pydrawing import Color

def load_password_protected_document():
    # Provide the password through LoadOptions
    load_options = LoadOptions()
    load_options.password = "secret"

    annotator = Annotator("./protected.docx", load_options=load_options)
    try:
        area = AreaAnnotation()
        area.box = Rectangle(100, 100, 100, 100)
        area.background_color = Color.yellow.to_argb()
        area.page_number = 0
        area.message = "Annotated a password-protected document"
        annotator.add(area)
        annotator.save(file_path="./output.docx")
    finally:
        annotator.dispose()

    print("Password-protected document loaded and annotated. Output saved to ./output.docx.")

if __name__ == "__main__":
    load_password_protected_document()
