from groupdocs.annotation import Annotator


def remove_annotation_by_id():
    with Annotator("result.xlsx") as annotator:
        annotator.remove(1)
        annotator.save("removed.xlsx")


if __name__ == "__main__":
    remove_annotation_by_id()