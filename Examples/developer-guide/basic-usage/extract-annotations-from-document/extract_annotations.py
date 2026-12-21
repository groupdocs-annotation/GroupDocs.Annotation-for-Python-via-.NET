from groupdocs.annotation import Annotator


def extract_annotations():
    # annotated.pdf must already contain annotations
    with Annotator("annotated.pdf") as annotator:
        annotations = annotator.get()
        for annotation in annotations:
            print(f"{annotation.id}: {type(annotation).__name__} on page {annotation.page_number + 1}, "
                  f"by {annotation.user.name}: {annotation.message}")

        # Write the same annotations to an XML file
        annotator.export_annotations_to_xml_file("annotations.xml")


if __name__ == "__main__":
    extract_annotations()