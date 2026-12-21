from groupdocs.annotation import Annotator


def remove_markup():
    with Annotator("result.pdf") as annotator:
        annotator.remove(1)  # by id
        annotator.save("clean.pdf")


if __name__ == "__main__":
    remove_markup()