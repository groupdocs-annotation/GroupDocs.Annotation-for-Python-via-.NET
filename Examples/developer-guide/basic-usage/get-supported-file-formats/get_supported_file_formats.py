from groupdocs.annotation import FileType


def get_supported_file_formats():
    supported_file_types = sorted(FileType.get_supported_file_types(), key=lambda f: f.extension)
    for file_type in supported_file_types:
        print(file_type)


if __name__ == "__main__":
    get_supported_file_formats()