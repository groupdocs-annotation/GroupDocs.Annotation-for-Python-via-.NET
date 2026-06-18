from groupdocs.annotation import Annotator

def remove_all_annotations():
    # Open an annotated document and remove every annotation
    annotator = Annotator("./annotated.pdf")
    try:
        annotations = annotator.get()
        if annotations:
            annotator.remove(annotations_to_delete=annotations)
        annotator.save(file_path="./output.pdf")
    finally:
        annotator.dispose()

    print(f"Removed all annotations. Output saved to ./output.pdf.")

if __name__ == "__main__":
    remove_all_annotations()
