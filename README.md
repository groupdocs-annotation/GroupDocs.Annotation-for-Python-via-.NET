# GroupDocs.Annotation for Python via .NET - Code Examples

[![banner](https://raw.githubusercontent.com/groupdocs/groupdocs.github.io/master/img/banners/groupdocs-annotation-common-banner.png)](https://releases.groupdocs.com/annotation/python-net/)

[Product Page](https://products.groupdocs.com/annotation/python-net/) | [Docs](https://docs.groupdocs.com/annotation/python-net/) | [Demos](https://products.groupdocs.app/annotation/family) | [API Reference](https://reference.groupdocs.com/annotation/python-net/) | [Blog](https://blog.groupdocs.com/category/annotation/) | [Search](https://search.groupdocs.com/) | [Free Support](https://forum.groupdocs.com/c/annotation/) | [Temporary License](https://purchase.groupdocs.com/temporary-license)

[GroupDocs.Annotation for Python via .NET](https://products.groupdocs.com/annotation/python-net/) adds annotations, markups, and comments to documents and images: highlight, underline, strike out, or replace text; draw area, ellipse, point, arrow, distance, and polyline shapes; add watermarks, text fields, links, and image stamps; thread replies; and get, remove, import, or export annotations.

## Features

- **Text Markup**: Highlight, underline, strike out, squiggly-underline, redact, or replace text.
- **Graphic Annotations**: Add area, ellipse, point, arrow, distance, and polyline shapes with configurable pen and fill colors.
- **Rich Annotations**: Add watermarks, text fields, hyperlinks, image stamps, and PDF form components.
- **Comments & Replies**: Attach an author and threaded replies to any annotation.
- **Manage Annotations**: Add, update, get, and remove annotations by id, type, or instance; export and import them as XML.
- **Previews & Command Line**: Render pages with their annotations, and annotate from the terminal with `groupdocs-annotation`.
- **On-Premise**: No MS Office or OpenOffice installation required.

## Supported File Formats

GroupDocs.Annotation for Python via .NET supports a wide range of file formats, including Word, Excel, PowerPoint, PDF, Visio, OpenDocument, Image, CAD, Email, HTML, and many others. See the [full list of supported formats](https://docs.groupdocs.com/annotation/python-net/getting-started/supported-document-formats/) for details.

## Get Started

1. **Set Up Environment**: Ensure that [Python 3.5+](https://www.python.org/downloads/) is installed on your system.

2. **Get the Code**: Clone or download this repository.

   ```bash
   git clone git@github.com:groupdocs-annotation/GroupDocs.Annotation-for-Python-via-.NET.git
   ```

3. **Navigate to the `Examples` Folder**

   ```bash
   cd ./GroupDocs.Annotation-for-Python-via-.NET/Examples
   ```

4. **Install Package**: `groupdocs-annotation-net` 26.12.0 is not on PyPI yet. Download the platform-specific `.whl` file from the [GroupDocs Releases](https://releases.groupdocs.com/annotation/python-net/) website (`win_amd64`, `manylinux*_x86_64`, `macosx_*_arm64`, `macosx_*_x86_64`) and `groupdocs_shared_net-26.11.0-py3-none-any.whl` from PyPI into one folder, for example `wheels`, and install both from there:

   ```bash
   pip install --no-index --find-links ./wheels groupdocs-annotation-net
   ```

   Once the version is on PyPI, install the dependencies with pip instead: `pip install -r requirements.txt`.

5. **Configure License (Optional)**: `run_all_examples.py` applies a license automatically when the `GROUPDOCS_LIC_PATH` environment variable holds the absolute path of your `.lic` file.

   With a license applied, examples run with the full feature set; without one, only the first four pages of a document are processed, and every annotated page carries an evaluation line. Get a free 30-day [temporary license](https://purchase.groupdocs.com/temporary-license) for evaluation.

6. **Run the Examples**: To run all the examples, execute the following command:

   ```bash
   python ./run_all_examples.py
   ```

   You can also run individual examples by navigating to the folder containing the example script and running it. Output files are placed in the same folder as the script file.

   On Linux and macOS, `run_all_examples.py` skips `add_image_annotation.py`, `change_image_quality.py`, `generate_pages_preview.py`, `generate_preview_with_release.py`, `generate_preview_with_size.py`, `image_annotation_from_url.py`, `load_custom_fonts.py`, `put_image_over_text.py`, `render_pages.py`, `set_preview_resolution.py`: GroupDocs.Annotation 26.12 renders PDF pages, and loads an image from a path or a URL, with System.Drawing, which works on Windows only.

## Run with Docker

The repository ships a `Dockerfile` that builds a Linux image with Python 3.13, the system packages the examples need (`libicu-dev`, `libfontconfig1`, `fontconfig`, `ttf-mscorefonts-installer`), and the `groupdocs-annotation-net` package preinstalled. The image installs the package from PyPI, so it builds once `groupdocs-annotation-net` 26.12.0 is published there.

```bash
# Build the image
docker build -t annotation-examples .

# Run unlicensed (evaluation mode)
docker run --rm annotation-examples

# Run with a license mounted from the host
docker run --rm \
    -v /path/to/license:/lic:ro \
    -e GROUPDOCS_LIC_PATH=/lic/your-license.lic \
    annotation-examples
```

On Windows with Git Bash, set `export MSYS_NO_PATHCONV=1` before `docker run` to prevent MSYS from rewriting the mounted license path.

## AI agents and LLM integration

The `groupdocs-annotation-net` wheel ships a bundled `AGENTS.md` reference for AI coding assistants (Claude Code, Cursor, GitHub Copilot in agent mode, and similar). Once the package is installed, the reference is discovered automatically at `groupdocs/annotation/AGENTS.md` — it covers canonical imports, quick-start usage, licensing, the API surface table, and troubleshooting.

For on-demand documentation lookups, combine the bundled `AGENTS.md` with the GroupDocs MCP server at `https://docs.groupdocs.com/mcp`. See the [AI agents and LLM integration](https://docs.groupdocs.com/annotation/python-net/agents-and-llm-integration/) page for the per-tool setup snippets.

## Continuous integration

The `.github/workflows/` directory contains the CI matrix that runs the full example suite. Until `groupdocs-annotation-net` 26.12.0 is on PyPI it runs on demand only (Actions > Run Examples > Run workflow); after that, on every push. The matrix is reproducible locally via the `Dockerfile` above.

## More Resources

Find additional details and examples in the [GroupDocs.Annotation for Python via .NET documentation](https://docs.groupdocs.com/annotation/python-net/).

We also offer **GroupDocs.Annotation** packages for other platforms:
* [**GroupDocs.Annotation for .NET**](https://products.groupdocs.com/annotation/net/)
* [**GroupDocs.Annotation for Java**](https://products.groupdocs.com/annotation/java/)

---

[Product Page](https://products.groupdocs.com/annotation/python-net/) | [Docs](https://docs.groupdocs.com/annotation/python-net/) | [Demos](https://products.groupdocs.app/annotation/family) | [API Reference](https://reference.groupdocs.com/annotation/python-net/) | [Blog](https://blog.groupdocs.com/category/annotation/) | [Search](https://search.groupdocs.com/) | [Free Support](https://forum.groupdocs.com/c/annotation/) | [Temporary License](https://purchase.groupdocs.com/temporary-license)
