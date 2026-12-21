import shutil

from groupdocs.annotation import Annotator


def change_image_quality():
    # add_image_to_document() writes into the PDF file it is given, which must not be the one the Annotator has open
    shutil.copyfile("input.pdf", "result.pdf")
    with Annotator("input.pdf") as annotator:
        pdf_file = "result.pdf"  # the PDF file the image is inserted into
        jpg_file = "image.jpg"   # the JPG file to insert
        page_number = 1          # the page the image goes on
        image_quality = 10       # the image quality, from 1 to 100
        annotator.document.add_image_to_document(pdf_file, jpg_file, page_number, image_quality)


if __name__ == "__main__":
    change_image_quality()