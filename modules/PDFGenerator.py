import os
from pathlib import Path

MSYS2_UCRT_BIN = r"C:\msys64\ucrt64\bin"
if os.name == "nt":
    if os.path.exists(MSYS2_UCRT_BIN):
        os.add_dll_directory(MSYS2_UCRT_BIN)
        os.environ["PATH"] = MSYS2_UCRT_BIN + os.pathsep + os.environ.get("PATH", "")

from weasyprint import HTML, CSS


class PDFGenerator:
    def __init__(self):
        self._reporo_dir = Path(__file__).resolve().parent.parent

    def generate_pdf(self, format_: str, pdf_filename: str, html_string: str) -> bool:
        try:
            base_url = str(self._reporo_dir / "images")
            css_paths = self._get_css_paths(format_)
            pdf_path = str(self._reporo_dir / "output" / f"{pdf_filename}.pdf")

            html_obj = HTML(string=html_string, base_url=base_url)
            css_objs = [CSS(filename=f) for f in css_paths]

            html_obj.write_pdf(target=pdf_path, stylesheets=css_objs)
            return True
        except Exception as e:
            print(e)
            return False

    def _get_css_paths(self, format_: str) -> list:
        css_dir = self._reporo_dir / "static" / "css"
        default_css_path = str(css_dir / "default.css")
        custom_css_path = str(css_dir / format_ / "style.css")
        return (default_css_path, custom_css_path)
