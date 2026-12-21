from groupdocs.annotation import Annotator


def get_version_annotations():
    with Annotator("result.pdf") as annotator:
        annotations = annotator.get_version("CUSTOM_VERSION")
        for annotation in annotations:
            print(f"{annotation.id}: {type(annotation).__name__}")


if __name__ == "__main__":
    get_version_annotations()