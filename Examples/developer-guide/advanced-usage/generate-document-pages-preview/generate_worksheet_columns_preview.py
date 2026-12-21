import os

from groupdocs.annotation import Annotator
from groupdocs.annotation.options import PreviewOptions, WorksheetColumnsRange


def generate_worksheet_columns_preview():
    os.makedirs("preview_pages", exist_ok=True)
    preview_options = PreviewOptions(
        lambda page_number: open(f"preview_pages/page{page_number}.png", "wb"),
        lambda page_number, stream: stream.close())
    preview_options.worksheet_columns.append(WorksheetColumnsRange("Sheet1", 2, 3))
    preview_options.worksheet_columns.append(WorksheetColumnsRange("Sheet1", 1, 1))

    with Annotator("input.xlsx") as annotator:
        annotator.document.generate_preview(preview_options)


if __name__ == "__main__":
    generate_worksheet_columns_preview()