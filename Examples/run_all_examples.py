import os
import sys
import traceback
import subprocess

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

This script runs a series of examples showcasing how to load, annotate, and save documents and images with GroupDocs.Annotation.
Each example demonstrates different use cases and functionalities such as:

- Adding area, ellipse, point, arrow, distance, and polyline annotations.
- Highlighting, underlining, striking out, and replacing text.
- Adding watermarks, text fields, hyperlinks, image stamps, and form components.
- Attaching comments and threaded replies to annotations.
- Getting, updating, and removing annotations; exporting and importing them as XML.
- Loading documents from a path, a stream, or a URL, password-protected files, and linked resources.
- Saving specific annotation types, and rendering page previews.

Enjoy exploring the GroupDocs API!

=======================================================
"""
    print(intro_text)

def announce_license():
    """Report whether GROUPDOCS_LIC_PATH points at a usable license file."""
    license_path = os.environ.get("GROUPDOCS_LIC_PATH")
    if license_path and os.path.exists(license_path):
        print(GREEN + "License available at: " + license_path + RESET + "\n")
    else:
        print(YELLOW + "No license file found. Running in evaluation mode." + RESET + "\n")

def run_example(base_dir, example_path):
    """Run a single example as a subprocess via the _run_example.py wrapper.

    A fresh subprocess per example resets the evaluation build's documents-per-
    process budget; the wrapper applies the license and makes evaluation-mode and
    missing-font errors non-fatal so the suite stays green unlicensed."""
    full_path = os.path.join(base_dir, example_path)
    example_dir = os.path.dirname(full_path)
    wrapper = os.path.join(base_dir, "_run_example.py")
    result = subprocess.run(
        [sys.executable, wrapper, full_path], cwd=example_dir, env=os.environ.copy())
    if result.returncode != 0:
        raise RuntimeError("subprocess exited with code {}".format(result.returncode))

examples = [
    "getting-started/hello-world/hello_world.py",
    "getting-started/quick-start-guide/annotate_quarterly_review.py",
    "getting-started/quick-start-guide/read_markup.py",
    "getting-started/quick-start-guide/remove_markup.py",
    "getting-started/quick-start-guide/remove_reviewer_markup.py",
    "getting-started/quick-start-guide/render_pages.py",
    "licensing/set_license_from_file.py",
    "licensing/set_license_from_stream.py",
    "licensing/set_metered_license.py",
    "getting-started/network-access-and-data-privacy/image_annotation_from_url.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-area-annotation/add_area_annotation.py",
    "developer-guide/basic-usage/add-component-to-the-document/add-button-component/add_button_component.py",
    "developer-guide/basic-usage/add-component-to-the-document/add-checkbox-component/add_checkbox_component.py",
    "developer-guide/basic-usage/add-component-to-the-document/add-dropdown-component/add_dropdown_component.py",
    "developer-guide/basic-usage/get-supported-file-formats/get_supported_file_formats.py",
    "developer-guide/basic-usage/working-with-annotation-replies/add-replies-to-annotation/add_replies_to_annotation.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-arrow-annotation/add_arrow_annotation.py",
    "developer-guide/basic-usage/get-file-info/get_file_info.py",
    "developer-guide/basic-usage/working-with-annotation-replies/remove-annotation-replies/remove_reply.py",
    "developer-guide/basic-usage/working-with-annotation-replies/remove-annotation-replies/remove_replies_by_user.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-distance-annotation/add_distance_annotation.py",
    "developer-guide/basic-usage/working-with-annotation-replies/update-annotation-replies/update_reply.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-ellipse-annotation/add_ellipse_annotation.py",
    "developer-guide/basic-usage/extract-annotations-from-document/extract_annotations.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-highlight-annotation/add_highlight_annotation.py",
    "developer-guide/basic-usage/remove-annotation-from-document/remove_annotation_by_id.py",
    "developer-guide/basic-usage/remove-annotation-from-document/remove_annotation_by_object.py",
    "developer-guide/basic-usage/remove-annotation-from-document/remove_annotations_by_ids.py",
    "developer-guide/basic-usage/remove-annotation-from-document/remove_annotations_by_objects.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-image-annotation/add_image_annotation.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-image-annotation/add_image_annotation_from_bytes.py",
    "developer-guide/basic-usage/update-annotations/update_annotation.py",
    "developer-guide/basic-usage/update-annotations/update_annotations_with_list.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-link-annotation/add_link_annotation.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-point-annotation/add_point_annotation.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-polyline-annotation/add_polyline_annotation.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-replacement-annotation/add_replacement_annotation.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-resource-redaction-annotation/add_resource_redaction_annotation.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-strikeout-annotation/add_strikeout_annotation.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-text-field-annotation/add_text_field_annotation.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-text-search-annotation/add_text_search_annotation.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-text-redaction-annotation/add_text_redaction_annotation.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-squiggly-annotation/add_squiggly_annotation.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-underline-annotation/add_underline_annotation.py",
    "developer-guide/basic-usage/add-annotation-to-the-document/add-watermark-annotation/add_watermark_annotation.py",
    "developer-guide/advanced-usage/loading/load-password-protected-documents/load_password_protected_document.py",
    "developer-guide/advanced-usage/loading/loading-documents-from-different-sources/load-document-from-local-disk/load_from_local_disk.py",
    "developer-guide/advanced-usage/saving/filtering-annotation-types/save_ellipses_only.py",
    "developer-guide/advanced-usage/saving/filtering-annotation-types/save_annotation_types.py",
    "developer-guide/advanced-usage/loading/loading-documents-from-different-sources/load-document-from-stream/load_from_stream.py",
    "developer-guide/advanced-usage/loading/specify-file-type-when-loading-a-document/load_stream_with_file_type.py",
    "developer-guide/advanced-usage/loading/specify-file-type-when-loading-a-document/load_file_with_wrong_extension.py",
    "developer-guide/advanced-usage/loading/specify-file-type-when-loading-a-document/load_protected_stream_with_file_type.py",
    "developer-guide/advanced-usage/generate-document-pages-preview/generate_pages_preview.py",
    "developer-guide/advanced-usage/generate-document-pages-preview/generate_preview_with_size.py",
    "developer-guide/advanced-usage/generate-document-pages-preview/generate_preview_with_release.py",
    "developer-guide/advanced-usage/generate-document-pages-preview/generate_preview_without_comments.py",
    "developer-guide/advanced-usage/generate-document-pages-preview/generate_worksheet_columns_preview.py",
    "developer-guide/advanced-usage/loading/load-external-resources/preview_without_external_resources.py",
    "developer-guide/advanced-usage/loading/load-external-resources/allow_trusted_locations.py",
    "developer-guide/advanced-usage/loading/load-external-resources/serve_local_copy.py",
    "developer-guide/advanced-usage/loading/load-external-resources/load_all_external_resources.py",
    "developer-guide/advanced-usage/loading/loading-documents-from-different-sources/load-document-from-url/load_from_url.py",
    "developer-guide/advanced-usage/saving/save-specific-page-range/save_page_range.py",
    "developer-guide/advanced-usage/versioning-of-documents/save_version.py",
    "developer-guide/advanced-usage/versioning-of-documents/get_versions_list.py",
    "developer-guide/advanced-usage/versioning-of-documents/get_version_annotations.py",
    "developer-guide/advanced-usage/versioning-of-documents/load_version.py",
    "developer-guide/advanced-usage/getting-text-coordinates-from-document/get_text_coordinates.py",
    "developer-guide/advanced-usage/extracting-image-from-image-annotation/extract_image.py",
    "developer-guide/advanced-usage/compare-annotations-using-equals-method/compare_annotations.py",
    "developer-guide/advanced-usage/loading-custom-fonts/load_custom_fonts.py",
    "developer-guide/advanced-usage/put-image-annotation-over-text/put_image_over_text.py",
    "developer-guide/advanced-usage/set-document-preview-resolution/set_preview_resolution.py",
    "developer-guide/advanced-usage/change-image-quality/change_image_quality.py",
    "developer-guide/advanced-usage/export-annotations/export_annotations.py",
    "developer-guide/advanced-usage/import-annotations/import_annotations.py",
    "developer-guide/advanced-usage/rotatitng-pdf-documents/rotate_pdf.py",
    "developer-guide/advanced-usage/apply-roles/apply_roles.py",
    "use-cases/write-ai-review-comments/read_page_text.py",
    "use-cases/write-ai-review-comments/write_review_comment.py",
    "use-cases/write-ai-review-comments/remove_machine_review.py",
    "use-cases/write-ai-review-comments/render_review.py",
    "product-overview/annotate_area.py",
    "product-overview/annotate_review_round.py",
]

# Examples whose formats render on Windows only; skipped elsewhere.
WINDOWS_ONLY = {"add_image_annotation", "change_image_quality", "generate_pages_preview", "generate_preview_with_release", "generate_preview_with_size", "image_annotation_from_url", "load_custom_fonts", "put_image_over_text", "render_pages", "set_preview_resolution"}

print_intro()
announce_license()

base_dir = os.path.dirname(os.path.abspath(__file__))
passed = 0
failed = 0

for example in examples:
    if sys.platform != "win32" and os.path.splitext(os.path.basename(example))[0] in WINDOWS_ONLY:
        print(YELLOW + "Skipping " + example + ": " + 'GroupDocs.Annotation 26.12 renders PDF pages, and loads an image from a path or a URL, with System.Drawing, which works on Windows only' + RESET + "\n")
        continue
    print(YELLOW + "Running " + example + "..." + RESET)
    try:
        run_example(base_dir, example)
        print(GREEN + "Completed " + example + RESET + "\n")
        passed += 1
    except Exception as e:
        print(RED + "Error in {}: {}: {}".format(example, type(e).__name__, e) + RESET + "\n")
        failed += 1

print("\n{}Passed: {}{}  {}Failed: {}{}  Total: {}".format(GREEN, passed, RESET, RED, failed, RESET, passed + failed))

sys.exit(1 if failed else 0)
