from groupdocs.annotation import Annotator


def remove_annotations_by_ids():
    with Annotator("result.xlsx") as annotator:
        annotator.remove([1, 2, 3])
        annotator.save("removed.xlsx")


if __name__ == "__main__":
    remove_annotations_by_ids()