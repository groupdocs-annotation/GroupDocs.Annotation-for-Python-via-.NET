from groupdocs.annotation import Annotator


def remove_annotation_by_object():
    with Annotator("result.xlsx") as annotator:
        annotations = annotator.get()
        annotator.remove(annotations[0])
        annotator.save("removed.xlsx")


if __name__ == "__main__":
    remove_annotation_by_object()