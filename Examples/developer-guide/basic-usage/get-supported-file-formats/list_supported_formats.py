from groupdocs.annotation import FileType

def list_supported_formats():
    # Enumerate every file format GroupDocs.Annotation can open
    file_types = FileType.get_supported_file_types()
    print(f"Supported file formats ({len(file_types)}):")
    for file_type in file_types:
        print(f"  {file_type.extension:>8}  {file_type.file_format}")

if __name__ == "__main__":
    list_supported_formats()
