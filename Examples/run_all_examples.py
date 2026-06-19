import os
import subprocess
import sys

# Use UTF-8 for stdout on Windows to avoid encoding errors when printing
# output that contains special Unicode characters
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Console output colors
YELLOW = "\033[93m"
GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"

def print_intro():
    intro_text = """
=================================================================
Welcome to the GroupDocs.Annotation for Python via .NET Examples!
=================================================================

This script runs a series of examples showcasing how to load, annotate, and save
documents and images with GroupDocs.Annotation. Each example demonstrates a
different use case, such as:

- Adding area, ellipse, point, arrow, distance, and polyline annotations.
- Highlighting, underlining, striking out, and replacing text.
- Adding watermarks, text fields, hyperlinks, and image stamps.
- Attaching comments and threaded replies to annotations.
- Getting and removing annotations by id or instance.
- Loading documents from a path or stream, including password-protected files.
- Saving specific annotation types or page ranges.
- Setting and managing licenses.

Enjoy exploring the GroupDocs API!

=======================================================
"""
    print(intro_text)

def announce_license():
    """Report whether GROUPDOCS_LIC_PATH points at a usable license file."""
    license_path = os.environ.get("GROUPDOCS_LIC_PATH")
    if license_path and os.path.exists(license_path):
        print(f"{GREEN}License available at: {license_path}{RESET}\n")
    else:
        print(f"{YELLOW}No license file found. Running in evaluation mode.{RESET}\n")

def run_example(base_dir, example_path):
    """Run a single example as a subprocess via the _run_example.py wrapper.

    Each example uses paths relative to its own folder, so the working directory
    is set to the example's directory. A fresh subprocess per example resets the
    trial build's one-document-per-process budget, and the wrapper applies the
    license (when GROUPDOCS_LIC_PATH is set) and makes evaluation-mode limits and
    missing-font errors non-fatal so the suite stays green unlicensed.
    """
    full_path = os.path.join(base_dir, example_path)
    example_dir = os.path.dirname(full_path)
    wrapper = os.path.join(base_dir, "_run_example.py")

    result = subprocess.run(
        [sys.executable, wrapper, full_path],
        cwd=example_dir,
        env=os.environ.copy(),
    )
    if result.returncode != 0:
        raise RuntimeError(f"subprocess exited with code {result.returncode}")

examples = [
    "licensing/set_license_from_file.py",
    "licensing/set_license_from_stream.py",
    "licensing/set_metered_license.py",
    "getting-started/hello-world/hello_world.py",
    "developer-guide/basic-usage/get-supported-file-formats/list_supported_formats.py",
    "developer-guide/basic-usage/get-document-info/get_document_info.py",
    "developer-guide/basic-usage/add-annotations/add_area_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_ellipse_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_point_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_arrow_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_distance_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_polyline_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_text_field_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_watermark_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_image_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_resources_redaction_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_highlight_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_underline_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_strikeout_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_squiggly_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_replacement_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_text_redaction_annotation.py",
    "developer-guide/basic-usage/add-annotations/add_link_annotation.py",
    "developer-guide/basic-usage/get-annotations/get_all_annotations.py",
    "developer-guide/basic-usage/remove-annotations/remove_annotation_by_id.py",
    "developer-guide/basic-usage/remove-annotations/remove_all_annotations.py",
    "developer-guide/basic-usage/comments-and-replies/add_replies_to_annotation.py",
    "developer-guide/basic-usage/import-export-annotations/export_annotations_to_xml.py",
    "developer-guide/basic-usage/import-export-annotations/import_annotations_from_xml.py",
    "developer-guide/advanced-usage/loading-documents/load_from_local_disk.py",
    "developer-guide/advanced-usage/loading-documents/load_from_stream.py",
    "developer-guide/advanced-usage/loading-documents/load_password_protected_document.py",
    "developer-guide/advanced-usage/saving-documents/save_specific_annotation_types.py",
    "developer-guide/advanced-usage/saving-documents/save_specific_pages.py",
    "developer-guide/advanced-usage/generate-preview/generate_document_preview.py",
]

print_intro()
announce_license()

base_dir = os.path.dirname(__file__)
passed = 0
failed = 0

for example in examples:
    print(f"{YELLOW}Running {example}...{RESET}")
    try:
        run_example(base_dir, example)
        print(f"{GREEN}Completed {example}{RESET}\n")
        passed += 1
    except Exception as e:
        print(f"{RED}Error in {example}: {type(e).__name__}: {e}{RESET}\n")
        failed += 1

print(f"\n{GREEN}Passed: {passed}{RESET}  {RED}Failed: {failed}{RESET}  Total: {passed + failed}")

sys.exit(1 if failed else 0)
