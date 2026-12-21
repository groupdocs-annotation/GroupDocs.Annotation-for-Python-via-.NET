from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle, Reply
from groupdocs.annotation.models.annotation_models import AreaAnnotation


def make_reply(comment):
    reply = Reply()
    reply.comment = comment
    reply.replied_on = datetime.now()
    return reply


def update_annotations_with_list():
    with Annotator("input.pdf") as annotator:
        original = AreaAnnotation()
        original.id = 1
        original.background_color = 65535
        original.box = Rectangle(100, 100, 100, 100)
        original.created_on = datetime.now()
        original.message = "This is original annotation"
        original.replies = [make_reply("Original first comment"), make_reply("Original second comment")]

        # Add the original annotation
        annotator.add(original)
        annotator.save("result.pdf")

    # Open the annotated document
    with Annotator("result.pdf") as annotator:
        # Change some properties of the existing annotation
        updated = AreaAnnotation()
        # It is important to set the id of the existing annotation
        updated.id = 1
        updated.background_color = 255
        updated.box = Rectangle(0, 0, 50, 200)
        updated.created_on = datetime.now()
        updated.message = "This is updated annotation"
        updated.replies = [make_reply("Updated first comment"), make_reply("Updated second comment")]

        # Pass a list: it replaces every annotation of the document
        annotator.update([updated])
        annotator.save("updated.pdf")


if __name__ == "__main__":
    update_annotations_with_list()