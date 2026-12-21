from groupdocs.annotation import Annotator


def remove_machine_review():
    with Annotator("service-agreement.reviewed.docx") as annotator:
        machine_written = [a for a in annotator.get() if a.user is not None and a.user.name == "AI reviewer"]
        annotator.remove(machine_written)
        annotator.save("service-agreement.clean.docx")


if __name__ == "__main__":
    remove_machine_review()