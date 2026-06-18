from groupdocs.annotation import Annotator

def import_annotations_from_xml():
    # Load annotations from an XML file into a document, then save the result
    annotator = Annotator("./sample.pdf")
    try:
        annotator.import_annotations_from_xml_file(file_path="./annotations.xml")
        annotator.save(file_path="./output.pdf")
    finally:
        annotator.dispose()

    print("Imported annotations from ./annotations.xml. Output saved to ./output.pdf.")

if __name__ == "__main__":
    import_annotations_from_xml()
