from groupdocs.annotation import Annotator

def get_all_annotations():
    # Open a document that already contains annotations and list them
    annotator = Annotator("./annotated.pdf")
    try:
        annotations = annotator.get()
        print(f"Found {len(annotations)} annotation(s):")
        for annotation in annotations:
            print(f"  [{annotation.id}] {type(annotation).__name__}: {annotation.message}")
    finally:
        annotator.dispose()

if __name__ == "__main__":
    get_all_annotations()
