from groupdocs.annotation import Annotator


def get_versions_list():
    with Annotator("result.pdf") as annotator:
        version_keys = annotator.get_versions_list()
        for key in version_keys:
            print(key)


if __name__ == "__main__":
    get_versions_list()