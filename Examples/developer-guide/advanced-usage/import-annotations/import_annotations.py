from groupdocs.annotation import Annotator


def import_annotations():
    with Annotator("input.pdf") as annotator:
        annotator.import_annotations_from_xml_file("annotations.xml")
        annotator.save("result.pdf")


if __name__ == "__main__":
    import_annotations()