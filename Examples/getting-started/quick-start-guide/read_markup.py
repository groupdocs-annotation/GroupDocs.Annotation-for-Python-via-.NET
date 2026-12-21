from groupdocs.annotation import Annotator


def read_markup():
    with Annotator("result.pdf") as annotator:
        for annotation in annotator.get():
            author = annotation.user.name if annotation.user is not None else "-"
            print(f"#{annotation.id} {annotation.type.name} on page {annotation.page_number + 1}")
            print(f"   {annotation.message} - {author}")
            for reply in annotation.replies:
                print(f"   reply: {reply.comment}")


if __name__ == "__main__":
    read_markup()