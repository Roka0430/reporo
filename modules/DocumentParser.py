import re
import json
import html
from pathlib import Path
from modules import HTMLConverter


class DocumentParser:
    def __init__(self):
        self._reporo_dir = Path(__file__).resolve().parent.parent

    def parse_document(self, document_name: str) -> tuple[str, dict]:
        document_path = str(self._reporo_dir / "documents" / f"{document_name}.txt")
        with open(document_path, "r", encoding="utf-8") as f:
            full_text = f.read()

        formats_data = self._get_formats_data()
        format_ = full_text.split("\n")[0][3:]

        if format_ not in formats_data:
            print("Format Error")
            return None

        rendering_notation = self._get_rendering_notation()[format_]
        rendering_data = self._generate_rendering_data(rendering_notation, full_text)

        body_string = full_text.split("%%%end")[1]
        hc = HTMLConverter.HTMLConverter()
        rendering_data["body"] = hc.convert_html(body_string)

        return (format_, rendering_data)

    def _generate_rendering_data(self, rendering_notation: list, text: str) -> dict:
        rendering_data = {}
        for line in text.split("\n"):
            if line == "%%%end":
                break
            if not line.startswith("%%%") or "=" not in line:
                continue
            key, value = line[3:].split("=", 1)
            notation = list(filter(lambda x: x["key_ja"] == key, rendering_notation))[0]

            if notation["type"] == "str":
                rendering_data[notation["key"]] = value
            if notation["type"] == "json":
                rendering_data[notation["key"]] = self._to_list(value)
        return rendering_data

    def _to_list(self, json_string: str):
        formatted = re.sub(r"([^,\[\]]+)", r'"\1"', json_string)
        return json.loads(formatted)

    def _get_formats_data(self):
        formats_path = str(self._reporo_dir / "static" / "data" / "formats.json")
        with open(formats_path, "r", encoding="utf-8") as f:
            formats_data = json.load(f)
        return formats_data

    def _get_rendering_notation(self):
        rendering_path = str(self._reporo_dir / "static" / "data" / "rendering.json")
        with open(rendering_path, "r", encoding="utf-8") as f:
            rendering_notation = json.load(f)
        return rendering_notation
