from groupdocs.annotation import Annotator


def remove_replies_by_user():
    # annotated_file_with_replies.pdf already contains annotations with replies
    with Annotator("annotated_file_with_replies.pdf") as annotator:
        annotations = annotator.get()

        # Remove every reply of the first annotation written by Lena Park
        annotations[0].replies = [reply for reply in annotations[0].replies
                                  if reply.user.name != "Lena Park"]

        # Save the changes
        annotator.update(annotations)
        annotator.save("result.pdf")


if __name__ == "__main__":
    remove_replies_by_user()