import os

from groupdocs.annotation import License


def set_license_from_stream():
    license_path = os.path.abspath("GroupDocs.Annotation.lic")
    if not os.path.exists(license_path):
        print("License file not found: GroupDocs.Annotation.lic")
        return

    # Any readable binary stream works: an open file, a BytesIO, a resource of your package
    with open(license_path, "rb") as license_stream:
        License().set_license(license_stream)
    print("License applied from a stream")


if __name__ == "__main__":
    set_license_from_stream()