from datetime import datetime

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle, Reply, Role, User
from groupdocs.annotation.models.annotation_models import AreaAnnotation


def apply_roles():
    with Annotator("input.pdf") as annotator:
        editor_reply = Reply()
        editor_reply.comment = "This comment will be applied"
        editor_reply.replied_on = datetime.now()
        editor_reply.user = User(1, "Grace Holloway", Role.EDITOR)

        viewer_reply = Reply()
        viewer_reply.comment = "This comment will NOT be applied"
        viewer_reply.replied_on = datetime.now()
        viewer_reply.user = User(2, "Mateo Silva", Role.VIEWER)

        area = AreaAnnotation()
        area.background_color = 65535
        area.box = Rectangle(100, 100, 100, 100)
        area.created_on = datetime.now()
        area.message = "This is area annotation"
        area.opacity = 0.7
        area.page_number = 0
        area.replies = [editor_reply, viewer_reply]

        annotator.add(area)
        annotator.save("result.pdf")


if __name__ == "__main__":
    apply_roles()