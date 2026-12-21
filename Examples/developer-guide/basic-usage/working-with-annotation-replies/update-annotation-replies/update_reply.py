from groupdocs.annotation import Annotator


def update_reply():
    # result.pdf already contains annotations with replies
    with Annotator("result.pdf") as annotator:
        annotations = annotator.get()

        # Change the first reply of the first annotation
        annotations[0].replies[0].comment = "Updated reply"

        # Save the changes
        annotator.update(annotations)
        annotator.save("updated.pdf")


if __name__ == "__main__":
    update_reply()