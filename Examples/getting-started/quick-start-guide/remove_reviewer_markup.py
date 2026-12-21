from groupdocs.annotation import Annotator


def remove_reviewer_markup():
    with Annotator("result.pdf") as annotator:
        theirs = [a for a in annotator.get() if a.user is not None and a.user.name == "Grace Holloway"]
        annotator.remove(theirs)
        annotator.save("clean.pdf")


if __name__ == "__main__":
    remove_reviewer_markup()