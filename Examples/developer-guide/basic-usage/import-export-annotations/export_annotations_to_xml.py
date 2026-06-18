from groupdocs.annotation import Annotator

def export_annotations_to_xml():
    # Open an annotated document and write its annotations to an XML file
    annotator = Annotator("./annotated.pdf")
    try:
        annotator.export_annotations_to_xml_file(output_path="./exported_annotations.xml")
    finally:
        annotator.dispose()

    print("Exported annotations to ./exported_annotations.xml.")

if __name__ == "__main__":
    export_annotations_to_xml()
