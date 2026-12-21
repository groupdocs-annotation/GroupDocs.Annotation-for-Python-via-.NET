import io
from urllib.request import urlopen

from groupdocs.annotation import Annotator
from groupdocs.annotation.models import Rectangle
from groupdocs.annotation.models.annotation_models import AreaAnnotation


def get_remote_file(url):
    with urlopen(url, timeout=30) as response:
        return io.BytesIO(response.read())


def load_from_url():
    url = "https://docs.groupdocs.com/annotation/python-net/_sample_files/developer-guide/advanced-usage/loading/loading-documents-from-different-sources/load-document-from-url/input.pdf"
    with Annotator(get_remote_file(url)) as annotator:
        area = AreaAnnotation()
        area.box = Rectangle(100, 100, 100, 100)
        area.background_color = 65535
        annotator.add(area)
        annotator.save("result.pdf")


if __name__ == "__main__":
    load_from_url()