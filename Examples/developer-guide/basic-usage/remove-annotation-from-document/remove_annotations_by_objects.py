from groupdocs.annotation import Annotator


def remove_annotations_by_objects():
    with Annotator("result.xlsx") as annotator:
        annotations = annotator.get()
        annotator.remove(annotations)
        annotator.save("removed.xlsx")


if __name__ == "__main__":
    remove_annotations_by_objects()