<!-- generator:skip -->
# GroupDocs.Annotation for Python via .NET -- AGENTS.md

> Instructions for AI agents working with this package.

Add, edit and remove annotations and markup on documents and images -- area/point/arrow/ellipse/polyline/distance shapes, text highlight/underline/strikeout/squiggly/replacement/redaction, watermarks, image and link stamps, editable text fields, and threaded review comments (replies) -- then save the result in the document's own format, or export the annotations to XML. One API covers 39 file extensions: PDF, Word, Excel, PowerPoint, Visio, images, CAD drawings, HTML and email, with no Microsoft Office or other software installed.

## Install

```bash
pip install groupdocs-annotation-net
```

**Python**: 3.5 - 3.14 | **Platforms**: Windows x64, Linux x64 (glibc 2.27+), macOS 12+ (x64, ARM64) | pip also installs `groupdocs-shared-net`

## Resources

| Resource | URL |
|---|---|
| Documentation | https://docs.groupdocs.com/annotation/python-net/ |
| LLM-optimized docs | https://docs.groupdocs.com/annotation/python-net/llms-full.txt |
| API reference | https://reference.groupdocs.com/annotation/python-net/ |
| Code examples | https://github.com/groupdocs-annotation/GroupDocs.Annotation-for-Python-via-.NET |
| Release notes | https://releases.groupdocs.com/annotation/python-net/release-notes/ |
| PyPI | https://pypi.org/project/groupdocs-annotation-net/ |
| Free support forum | https://forum.groupdocs.com/c/annotation/ |
| Temporary license | https://purchase.groupdocs.com/temporary-license |

## MCP Server

If your environment has MCP configured, you can connect your AI tool to the GroupDocs documentation server for on-demand API lookups:

```json
{
  "mcpServers": {
    "groupdocs-docs": {
      "url": "https://docs.groupdocs.com/mcp"
    }
  }
}
```

Works with Claude Code (`~/.claude/settings.json`), Cursor (`.cursor/mcp.json`), VS Code Copilot (`.vscode/mcp.json`), and any MCP-compatible client. If MCP is unavailable, fall back to the LLM-optimized docs URL above and this file -- both are shipped inside the wheel.

## Imports

```python
from groupdocs.annotation import (
    Annotator, AnnotatorSettings, Document, License, Metered, FileType, IDocumentInfo,
    GroupDocsAnnotationException, LicenseError,
)
from groupdocs.annotation.models.annotation_models import (
    AnnotationBase,
    # shapes
    AreaAnnotation, ArrowAnnotation, EllipseAnnotation, PointAnnotation,
    PolylineAnnotation, DistanceAnnotation,
    # text markup
    HighlightAnnotation, UnderlineAnnotation, StrikeoutAnnotation, SquigglyAnnotation,
    ReplacementAnnotation, TextRedactionAnnotation, ResourcesRedactionAnnotation,
    # content
    WatermarkAnnotation, ImageAnnotation, LinkAnnotation, TextFieldAnnotation,
)
from groupdocs.annotation.models import (
    Rectangle, Point, Reply, User, PageInfo,
    BorderStyle, BoxStyle, PenStyle, HorizontalAlignment, VerticalAlignment, RotationDocument,
)
from groupdocs.annotation.options import (
    LoadOptions, SaveOptions, PreviewOptions, PreviewFormats, AnnotationType,
    ExternalResourceHandler, ExternalResourceLoadingArgs,
)
from groupdocs.annotation.exceptions import (
    AnnotatorException, FileTypeNotSupportedException,
    PasswordProtectedFileException, CorruptedOrDamagedFileException,
)
from groupdocs.annotation.logging import ConsoleLogger
```

## Open + annotate + save (the core workflow)

`Annotator` is the entry point. The flow is always: **open -> one or more `add(...)` calls -> `save(...)`**. Each annotation is a plain object you configure with properties, then hand to `add`. Use `Annotator` as a context manager so the native document handle is released.

```python
from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation

with Annotator("document.pdf") as annotator:
    area = AreaAnnotation()
    area.box = Rectangle(100, 100, 200, 80)   # x, y, width, height
    area.page_number = 0                      # annotations count pages from 0
    area.message = "Review this"
    annotator.add(area)
    annotator.save("annotated.pdf")
```

**`Annotator(...)` constructor.** `Annotator(file_path)` or `Annotator(stream)`, optionally with `LoadOptions` and/or `AnnotatorSettings`. A password goes on the options: `options = LoadOptions(); options.password = "..."`. A document opened from a stream should name its format: `options.file_type = FileType.from_file_name_or_extension("report.pdf")`.

**`add(...)`** accepts a single annotation or a list. **`save(...)`** writes to a path or a writable stream (an `io.BytesIO` holds the document after the call); pass `SaveOptions` to choose annotation types. Its page options (`first_page`/`last_page`, `only_annotated_pages`) keep the wrong annotations in this version (see *Troubleshooting*). Without a path, `save()` writes back into the input file.

**Coordinates and colors.** Geometry uses `Rectangle(x, y, width, height)` and `Point(x, y)` from `groupdocs.annotation.models`, in points. A `box` is measured from the page's top left; the `points` of text markup are PDF coordinates, measured from the page's bottom left. Colors are **`0xRRGGBB` integers** (`0xFF0000` is red, `65535` is cyan), not `Color` objects; transparency is `opacity`.

**Page numbers.** An annotation's `page_number` counts from 0; preview `page_numbers`, the preview callbacks and the `groupdocs-annotation` command count from 1.

## Operations

### Shape annotations (area / ellipse / arrow / point / distance / polyline)

```python
from groupdocs.annotation import Annotator
from groupdocs.annotation.models import PenStyle, Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation, EllipseAnnotation

area = AreaAnnotation()
area.box = Rectangle(100, 100, 200, 80)
area.background_color = 0xFFFF00  # 0xRRGGBB: yellow
area.pen_color = 0xFF0000         # red
area.pen_width = 2
area.pen_style = PenStyle.SOLID
area.opacity = 0.7
area.page_number = 0
area.message = "Flagged region"

ellipse = EllipseAnnotation()
ellipse.box = Rectangle(50, 200, 120, 60)
ellipse.page_number = 0

with Annotator("document.pdf") as annotator:
    annotator.add([area, ellipse])     # several at once
    annotator.save("annotated.pdf")
```

Shape types share `box`, `background_color`/`pen_color`, `pen_width`, `pen_style` (`PenStyle`) and `opacity`. `ArrowAnnotation` and `DistanceAnnotation` take the same box surface. A `PolylineAnnotation` also needs `svg_path`, its line as an SVG path in page points (`polyline.svg_path = "M250,47l25,-6l25,6l25,-6l25,6"`): without it `save()` fails with "Object reference not set to an instance of an object".

### Text markup (highlight / underline / strikeout / squiggly / replacement)

```python
from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Point
from groupdocs.annotation.models.annotation_models import HighlightAnnotation

highlight = HighlightAnnotation()
highlight.font_color = 65535
highlight.page_number = 0
# Quad points around the target text, from the page's bottom left (top-left, top-right, bottom-left, bottom-right):
highlight.points = [Point(80, 750), Point(240, 750), Point(80, 730), Point(240, 730)]

with Annotator("document.pdf") as annotator:
    annotator.add(highlight)
    annotator.save("highlighted.pdf")
```

Text-markup types expose `points` (a list of `Point` around the marked text) and `font_color`; `UnderlineAnnotation`, `StrikeoutAnnotation`, `SquigglyAnnotation` and `ReplacementAnnotation` follow the same shape. Each needs `points`: without them `add()` raises "Value cannot be null. (Parameter 'collection')", and `equals()` raises when either annotation has none. A `ReplacementAnnotation` also needs its new text in `text_to_replace` (without it `save()` fails with "Object reference not set to an instance of an object") and `font_color`: without that, `save()` fails with "Nullable object must have a value" and leaves an empty output file, which stays locked for a while. On a PDF it rewrites the page's text, and removing it does not bring the old text back.

### Review comments (replies)

```python
from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle, Reply
from groupdocs.annotation.models.annotation_models import AreaAnnotation

question = Reply()
question.comment = "Please double-check this"
answer = Reply()
answer.comment = "Confirmed"

area = AreaAnnotation()
area.box = Rectangle(80, 80, 160, 60)
area.page_number = 0
area.replies = [question, answer]   # a comment thread on any annotation

with Annotator("document.pdf") as annotator:
    annotator.add(area)
    annotator.save("reviewed.pdf")
```

`Reply` has `comment`, `user` (a `User`), `replied_on`, `parent_reply` and `id`.

### Content annotations (watermark / image / link / text field)

```python
import base64
from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import ImageAnnotation, WatermarkAnnotation

watermark = WatermarkAnnotation()
watermark.box = Rectangle(100, 300, 300, 80)
watermark.text = "DRAFT"
watermark.font_size = 48
watermark.opacity = 0.4
watermark.page_number = 0

image = ImageAnnotation()
image.box = Rectangle(400, 60, 120, 60)
with open("stamp.png", "rb") as fh:
    image.image_data = base64.b64encode(fh.read()).decode("ascii")
image.page_number = 0

with Annotator("document.docx") as annotator:
    annotator.add([watermark, image])
    annotator.save("stamped.docx")
```

Give an image as `image_data` (its bytes, base64): it works with a read-only file, and on Linux and macOS for every format but PDF while `opacity` stays at 1. `image_path`, and an image `opacity` below 1, work on Windows only (see *Platform limits*). `LinkAnnotation` (set `url`) and `TextFieldAnnotation` (set `text`) are created and added the same way. HTML and email documents refuse area, watermark and image annotations.

### List, update, remove

```python
from groupdocs.annotation import Annotator

with Annotator("annotated.pdf") as annotator:
    annotations = annotator.get()             # every annotation -> list
    if annotations:
        annotations[0].message = "Updated"
        annotator.update(annotations[0])      # push a changed annotation back (matched by id)
        annotator.remove(annotations[0])      # by object, by id, or a list of either
    annotator.save("edited.pdf")
```

### Annotation versions

```python
from groupdocs.annotation import Annotator

with Annotator("annotated.pdf") as annotator:
    for version in annotator.get_versions_list():
        for a in annotator.get_version(version):
            print(version, a.id, a.message)
```

### Page previews and document info

```python
from groupdocs.annotation import Annotator
from groupdocs.annotation.options import PreviewFormats, PreviewOptions

def create_page_stream(page_number):
    return open("page-%d.png" % page_number, "wb")

with Annotator("document.docx") as annotator:
    info = annotator.document.get_document_info()   # file type, page count, page sizes
    print(info.file_type.extension, info.page_count)
    options = PreviewOptions(create_page_stream)
    options.preview_format = PreviewFormats.PNG
    options.page_numbers = [1, 2]                   # previews count pages from 1
    annotator.document.generate_preview(options)
```

To render into memory, return an `io.BytesIO()` from the create callback: it holds the page once the page is released. A release callback written as `release(page_number, stream)`, passed as `PreviewOptions(create, release)`, receives it with the page number its create callback got. An exception in a release callback is printed ("Exception ignored in release callback ...") and does not fail the preview. A PDF preview does not draw ellipse annotations; the other annotations, and ellipses on other formats, are drawn.

### Import / export annotations (XML)

```python
from groupdocs.annotation import Annotator

with Annotator("annotated.pdf") as annotator:
    annotator.export_annotations_to_xml_file("annotations.xml")    # annotations -> XML

with Annotator("document.pdf") as annotator:
    annotator.import_annotations_from_xml_file("annotations.xml")  # XML -> annotations
    annotator.save("reimported.pdf")
```

These are the wrapper's names. The .NET methods are `ImportAnnotationsFromDocument` (writes the XML) and `ExportAnnotationsFromXMLFile` (reads it), whose verbs are inverted relative to the data direction.

### Streams and read-only files

`Annotator(path)`, `image_path` and `import_annotations_from_xml_file(path)` open their file for writing, so a read-only file fails with "Access to the path ... is denied". Pass the document as an open file with its type, the image as `image_data`, and import XML from a writable copy:

```python
import io
from groupdocs.annotation import Annotator, FileType
from groupdocs.annotation.options import LoadOptions

options = LoadOptions()
options.file_type = FileType.from_file_name_or_extension("document.pdf")
with open("document.pdf", "rb") as source:
    with Annotator(source, options) as annotator:
        print(annotator.document.get_document_info().page_count)
        result = io.BytesIO()
        annotator.save(result)                # BytesIO holds the document after save
```

A file object passed to `Annotator` stays open after the call; closing it is the caller's.

### Resources a document links to

The images and stylesheets an HTML document links to are **not fetched** by default (`LoadOptions.skip_external_resources` is `True`). For a trusted document: `options.skip_external_resources = False` loads them all; `options.whitelisted_resources = [url, ...]` loads only those; `options.external_resource_handler` decides per resource. The handler is a function `fn(args)` or an object with `on_loading(args)`; `args.uri` names the resource, `args.skipped = True` skips it, and `args.data` supplies its bytes. The engine scans only a whole `<html>` document, not a fragment.

```python
from groupdocs.annotation import Annotator
from groupdocs.annotation.options import LoadOptions

with open("page.html", "w") as fh:
    fh.write('<html><body><p>Report</p><img src="https://www.example.com/pixel.png"></body></html>')

def on_loading(args):
    args.skipped = not args.uri.startswith("https://cdn.example.com/")

options = LoadOptions()
options.skip_external_resources = False
options.external_resource_handler = on_loading
with Annotator("page.html", options) as annotator:
    print(annotator.document.get_document_info().page_count)
```

## Command line

The wheel installs `groupdocs-annotation` (also `python -m groupdocs.annotation`):

```bash
groupdocs-annotation add in.pdf out.pdf --type area --box 100,100,200,80 --page 1 --message "Check"
groupdocs-annotation add in.docx out.docx --type image --box 400,60,120,60 --image stamp.png
groupdocs-annotation list out.pdf --json
groupdocs-annotation remove out.pdf clean.pdf --type area
groupdocs-annotation export out.pdf annotations.xml
groupdocs-annotation import in.pdf annotations.xml again.pdf
groupdocs-annotation preview out.pdf pages --pages 1-3 --format png
groupdocs-annotation info out.pdf --json
groupdocs-annotation list-formats
```

`add --type` is one of `area`, `ellipse`, `arrow`, `text-field`, `watermark`, `image`. Pages count from 1. The output keeps the input's format. Inputs are only read (a read-only file works), and a failed command leaves no output file. `--type image` on a PDF fails on Linux and macOS (exit 1): the command refuses the engine's result, which opens with 0 pages. `--license SOURCE` applies a licence first. Exit code 2: a usage error; 1: the engine could not process the document.

## Licensing

```python
from groupdocs.annotation import License

# From file
License().set_license("path/to/license.lic")

# From stream
with open("path/to/license.lic", "rb") as f:
    License().set_license(f)
```

Or `export GROUPDOCS_LIC_PATH="path/to/license.lic"` (a file or a URL): it is applied at the first call into the engine, not at import.

Metered licensing is also available:

```python
import os
from groupdocs.annotation import Metered

public_key = os.environ.get("GROUPDOCS_METERED_PUBLIC_KEY")
private_key = os.environ.get("GROUPDOCS_METERED_PRIVATE_KEY")
if public_key and private_key:
    metered = Metered()
    metered.set_metered_key(public_key, private_key)
    print(metered.get_consumption_quantity(), metered.get_consumption_credit())
```

**Which licences work.** A "GroupDocs.Annotation for Python via .NET" licence; a licence for another product is refused. It covers only the versions released before its `SubscriptionExpiry` (an element of the `.lic` XML; `20271231` is 31 December 2027). This package contains the GroupDocs.Annotation engine 26.12.0, which the licence check dates 6 December 2026.

**Failures raise.** `License().set_license()` raises with the engine's reason: "The license is not valid for this product.", "The subscription included in this license allows free upgrades until ...", "Could not find file ...". A licence in `GROUPDOCS_LIC_PATH` that cannot be applied raises `LicenseError` from the first engine call until a licence is applied; `GROUPDOCS_LIC_STRICT=0` turns that into a `LicenseWarning` and evaluation mode.

**Evaluation mode** (no licence): only the first four pages are processed -- annotations on later pages are dropped without an error, previews stop at page 4, and `get_document_info()` reports `page_count` 0 and lists four pages -- and every annotated page carries "Created with evaluation version of GroupDocs.Annotation". A 30-day full license is free: https://purchase.groupdocs.com/temporary-license

## API Reference

### Annotator

| Method | Returns | Description |
|---|---|---|
| `Annotator(file_path / stream [, load_options [, settings]])` | | Open by path or binary stream; optional `LoadOptions` / `AnnotatorSettings`. Context manager. |
| `add(annotation)` / `add([annotations])` | `None` | Add one annotation or a list. |
| `update(annotation)` / `update([annotations])` | `None` | Replace annotations, matched by id. |
| `remove(annotation)` / `remove(id)` / `remove([...])` | `None` | Remove by object, by id, or a list of either. |
| `get()` / `get(AnnotationType.AREA)` | `list` | All annotations, or those of one type. |
| `get_versions_list()` | `list` | Annotation versions the document keeps. |
| `get_version(version)` | `list` | Annotations of one version. |
| `save(path)` / `save(stream)` / `save(path, SaveOptions)` | `None` | Draw the annotations and write the result; `save()` alone writes back into the input. |
| `export_annotations_to_xml_file(path)` | `None` | Write the annotations to an XML file (.NET `ImportAnnotationsFromDocument`). |
| `import_annotations_from_xml_file(path)` | `None` | Add the annotations of an XML file (.NET `ExportAnnotationsFromXMLFile`). |
| `dispose()` | `None` | Release native resources (handled by `with`). |

`Annotator` properties: `document` (`get_document_info()`, `generate_preview(...)`), `process_pages`. `AnnotatorSettings` carries `logger` / `cache`.

### Annotation types (`groupdocs.annotation.models.annotation_models`)

| Type | Notes |
|---|---|
| `AreaAnnotation`, `EllipseAnnotation` | `box` (`Rectangle`), `background_color`, `pen_color`, `pen_width`, `pen_style` (`PenStyle`), `opacity`. |
| `ArrowAnnotation`, `DistanceAnnotation`, `PolylineAnnotation` | Line and shape markups; `box`, and `svg_path` for a polyline. |
| `PointAnnotation` | A comment anchor at a point. |
| `HighlightAnnotation`, `UnderlineAnnotation`, `StrikeoutAnnotation`, `SquigglyAnnotation` | Text markup; `points` + `font_color`. |
| `ReplacementAnnotation`, `TextRedactionAnnotation`, `ResourcesRedactionAnnotation` | Replace or redact text, or redact a region. |
| `WatermarkAnnotation` | Text stamp: `text`, `font_size`, `font_color`, `opacity`, `angle`. |
| `ImageAnnotation` | Image stamp: `image_data` (base64) or `image_path`, `opacity`, `angle`. |
| `LinkAnnotation` | Hyperlink over text (`url`). |
| `TextFieldAnnotation` | Editable text field (`text`). |
| All | Inherit `id`, `message`, `page_number`, `replies`, `created_on`, `user`, `type` from `AnnotationBase`. |

### Options, models and enums

| Type | Notes |
|---|---|
| `LoadOptions([file_type])` | `password`, `file_type`, `version`, `font_directories`, `skip_external_resources`, `whitelisted_resources`, `external_resource_handler`. |
| `SaveOptions()` | `annotation_types`, `first_page`, `last_page`, `only_annotated_pages`, `version`. |
| `PreviewOptions(create_page_stream [, release_page_stream])` | `preview_format`, `page_numbers`, `width`, `height`, `resolution`. |
| `PreviewFormats` | `PNG`, `JPEG`, `BMP`. |
| `AnnotationType` | Annotation kinds, for `get(...)` and `SaveOptions.annotation_types`. |
| `FileType` | `from_file_name_or_extension(name)`, `get_supported_file_types()` (39 extensions). |
| `Rectangle(x, y, width, height)` / `Point(x, y)` | Geometry (from `...models`). |
| `Reply` | `comment`, `user`, `replied_on`, `parent_reply`, `id`. |
| `PenStyle`, `BorderStyle`, `BoxStyle`, `HorizontalAlignment`, `VerticalAlignment`, `RotationDocument` | Styling enums. |

### License / Metered

`License().set_license(path_or_stream)` / `Metered().set_metered_key(public, private)` / `Metered().get_consumption_quantity()` / `Metered().get_consumption_credit()`

## Key Patterns

- **Properties**: use `snake_case` -- auto-mapped to .NET `PascalCase`. Assigning a name the class does not have raises `AttributeError` with a "Did you mean" hint
- **Context managers**: `with Annotator(...) as a:` releases the document handle
- **Build then add**: construct an annotation, set its properties, then `add(it)` -- or `add([...])` for several
- **Colors are `0xRRGGBB` ints**: e.g. `annotation.background_color = 0xFFFF00` for yellow (not a `Color` object)
- **Pages**: annotations count from 0, previews and the command line from 1
- **Images**: prefer `image_data` (base64) to `image_path`
- **Streams**: pass `open("file", "rb")` (with `LoadOptions.file_type`) or `io.BytesIO(data)` where .NET expects a Stream; a `BytesIO` is filled after `save(stream)`
- **Enums**: case-insensitive, lazy-loaded (e.g. `PreviewFormats.PNG`, `AnnotationType.AREA`)
- **Exceptions**: catch `FileTypeNotSupportedException` / `CorruptedOrDamagedFileException` / `AnnotatorException`, all subclasses of `GroupDocsAnnotationException` (importable from the package root). A missing or wrong password does not raise `PasswordProtectedFileException` for Word or PDF documents: Word raises `GroupDocsAnnotationException` ("The document password is incorrect."), PDF `CorruptedOrDamagedFileException` ("... incorrect or empty password"); both name "password" in the message
- **Processes**: do not fork after the first call (`multiprocessing` with `fork`, `gunicorn --preload`); use `spawn`

## Platform limits

On Windows every format and operation works. On Linux and macOS the engine's .NET 10 build cannot draw with System.Drawing (Windows only), so until the engine is fixed:

| Formats | Linux / macOS |
|---|---|
| Word, spreadsheets, Visio | Annotations work; give images as `image_data` at full opacity (`image_path` or `opacity` below 1 fails); pages can be previewed |
| PDF | Annotations work except images (by either property); a PDF that already holds an image annotation cannot be saved until it is removed; `document.add_image_to_document` fails; pages cannot be previewed |
| Images (BMP, JPG, PNG, TIFF), CAD (DWG, DXF) | Info and previews work; no annotation can be added |
| Presentations (PPT, PPTX, PPS, PPSX, ODP) | Cannot be opened |

These fail with an error ending in "Unable to load shared library 'gdiplus.dll'"; installing `libgdiplus` does not help. An image on a PDF fails with "Invalid URI", with "Invalid index ... images count", or with no error and a result that opens with 0 pages. VSX stencils cannot be opened on any platform.

## Platform Requirements

| Platform | Requirements |
|---|---|
| Windows | 64-bit Python; nothing else |
| Linux | glibc 2.27+, ICU and fontconfig: `apt-get install libicu-dev libfontconfig1`; the Microsoft core fonts for watermarks and text (`ttf-mscorefonts-installer`) |
| macOS | 12 or newer, Intel or Apple Silicon; nothing else |

pip 20.3 or newer is needed to install. `libgdiplus` is not used.

## Upgrading from 26.6

- On Linux and macOS, presentations, `image_path` images, images below full opacity, any image on a PDF and saving a PDF that holds one, which 26.6.0 handled with `libgdiplus`, fail (see *Platform limits*).
- Linked resources of HTML documents are not fetched by default; 26.6.0 fetched them.
- A preview written to an `io.BytesIO` holds the page (26.6.0 left it empty); `release(page_number, stream)` gets the page number create got (26.6.0 passed 0 for page 1 of a Word document).
- A misspelled property raises `AttributeError`; 26.6.0 stored it silently.
- A licence that cannot be applied raises; `GROUPDOCS_LIC_PATH` is applied at the first engine call.
- `annotator.remove(annotator.get())` removes a list; 26.6.0 raised `TypeError`.
- A file object passed to `Annotator` stays open; 26.6.0 closed it.
- New: `LoadOptions.file_type`, the external-resource options, the `groupdocs-annotation` command.

## Troubleshooting

**"Unable to load shared library 'gdiplus.dll'" (`System.Drawing.Gdip`) on Linux/macOS** -- an operation the engine cannot do off Windows yet (see *Platform limits*); for an image annotation use `image_data` and leave `opacity` at 1 (not on a PDF).

**An image on a PDF: "Invalid URI", "Invalid index ... images count", or a result with 0 pages (Linux/macOS)** -- the engine cannot put an image on a PDF off Windows yet, and sometimes saves a broken file without an error. Check a saved PDF's `page_count`; the `groupdocs-annotation` command refuses such a result.

**Saving a PDF raises "Invalid index ... images count" although no image was added (Linux/macOS)** -- the PDF already holds an image annotation, added on Windows, and the engine cannot save such a PDF off Windows yet. Remove the image annotations first (`annotator.remove(annotator.get(AnnotationType.IMAGE))`, with `AnnotationType` from `groupdocs.annotation.options`), or save it on Windows.

**`Access to the path '...' is denied`** -- the engine opens file paths for writing. Pass `open(path, "rb")` with `LoadOptions.file_type`, images as `image_data`, and XML from a writable copy.

**Annotations after page 4 missing, `page_count` 0, or "Created with evaluation version of GroupDocs.Annotation"** -- no licence. Apply one with `License().set_license(...)` or set `GROUPDOCS_LIC_PATH`.

**`The license is not valid for this product.` / `... allows free upgrades until ...`** -- a licence for another product, or one whose subscription ended before this version was released.

**"The document password is incorrect." (Word) / `CorruptedOrDamagedFileException` "... incorrect or empty password" (PDF)** -- the source is encrypted and the password is missing or wrong: set `LoadOptions.password`. The engine raises these, not `PasswordProtectedFileException`.

**`FileTypeNotSupportedException` / `CorruptedOrDamagedFileException`** -- the format is not one of the 39 supported extensions, or the file is damaged (or, for a PDF, encrypted: see above).

**`save()` fails with "Nullable object must have a value" and leaves an empty file** -- a `ReplacementAnnotation` without `font_color`: set it. The empty file stays locked until .NET's garbage collector releases it, so save to another path.

**`save()` fails with "Nullable object must have a value" or "Object reference not set to an instance of an object"** -- an annotation without a property it needs: `style` on a `CheckBoxComponent`, `svg_path` on a `PolylineAnnotation`, `text_to_replace` on a `ReplacementAnnotation`. A `ButtonComponent` saves with the properties the Docs' example sets (`box`, `style`, `pen_color`, `border_color`, `button_color`, `border_width`, `page_number`).

**A linked image or style is missing from an HTML result** -- linked resources are not fetched by default; see *Resources a document links to*.

**A save with `first_page`/`last_page` loses the first page's annotations and draws the next page's on it; `only_annotated_pages` keeps the page before each annotated one, and raises "Invalid index ... [1..n]" for one on the first page** -- the engine reads `page_number` as counting from 1 in these options. Save the whole document instead.

**A PDF watermark fails with "Font Arial was not found" (Linux)** -- install the Microsoft core fonts: `apt-get install ttf-mscorefonts-installer && fc-cache -f`.

**Exit code 134, `Couldn't find a valid ICU package` (Linux)** -- install ICU (`apt-get install libicu-dev`); do NOT set `DOTNET_SYSTEM_GLOBALIZATION_INVARIANT`.

**`RuntimeError: The .NET runtime cannot be used in a process forked after it started`** -- use the `spawn` start method, or start workers before the first call.

**`is not a supported wheel on this platform`** -- the OS is older than glibc 2.27 / macOS 12, or pip is older than 20.3.

**Still stuck?** Post your question at https://forum.groupdocs.com/c/annotation/ -- the development team responds directly.
