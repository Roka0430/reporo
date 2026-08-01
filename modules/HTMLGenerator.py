from pathlib import Path
from jinja2 import Environment, FileSystemLoader


class HTMLGenerator:
    def __init__(self):
        self._reporo_dir = Path(__file__).resolve().parent.parent

    def generate_html(self, format_: str, rendering_data: dict) -> str:
        try:
            templates_path = str(self._reporo_dir / "templates" / format_)
            env = Environment(loader=FileSystemLoader(templates_path, encoding="utf-8"))
            template = env.get_template("template.html")
            return template.render(rendering_data)
        except Exception as e:
            print(e)
