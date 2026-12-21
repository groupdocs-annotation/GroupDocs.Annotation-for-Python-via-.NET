from groupdocs.annotation import Annotator


def remove_reply():
    # result.pdf already contains annotations with replies
    with Annotator("result.pdf") as annotator:
        annotations = annotator.get()

        # Remove the first reply of the first annotation
        replies = list(annotations[0].replies)
        del replies[0]
        annotations[0].replies = replies

        # Save the changes
        annotator.update(annotations)
        annotator.save("removed.pdf")


if __name__ == "__main__":
    remove_reply()