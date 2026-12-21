import os

from groupdocs.annotation import License


def set_license_from_file():
    license_path = os.path.abspath("GroupDocs.Annotation.lic")
    if not os.path.exists(license_path):
        print("License file not found: GroupDocs.Annotation.lic")
        return

    # Apply the license once, before the first Annotator
    License().set_license(license_path)
    print("License applied")


if __name__ == "__main__":
    set_license_from_file()