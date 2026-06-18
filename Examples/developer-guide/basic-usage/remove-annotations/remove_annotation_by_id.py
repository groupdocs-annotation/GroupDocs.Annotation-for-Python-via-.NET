from groupdocs.annotation import Annotator

def remove_annotation_by_id():
    # Open an annotated document and remove a single annotation by its id
    annotator = Annotator("./annotated.pdf")
    try:
        annotations = annotator.get()
        if annotations:
            annotator.remove(annotation_id=annotations[0].id)
        annotator.save(file_path="./output.pdf")
    finally:
        annotator.dispose()

    print("Removed the first annotation. Output saved to ./output.pdf.")

if __name__ == "__main__":
    remove_annotation_by_id()
