from groupdocs.annotation import Annotator


def export_annotations():
    # input.pdf already contains annotations
    with Annotator("input.pdf") as annotator:
        annotator.export_annotations_to_xml_file("annotations.xml")


if __name__ == "__main__":
    export_annotations()