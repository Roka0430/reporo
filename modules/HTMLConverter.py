import re
import json
from pathlib import Path


class HTMLConverter:
    FLAG_MAP = {"MULTILINE": re.MULTILINE, "DOTALL": re.DOTALL, "NONE": 0}

    def __init__(self):
        self._reporo_dir = Path(__file__).resolve().parent.parent

    def convert_html(self, body_string: str):
        notation = self._get_convert_notation()
        converted_string = self._convert(notation, body_string)

        start_tags = tuple({tag for no in notation for tag in no["start"]})
        output_lines = []
        level = 0
        for line in converted_string.split("\n"):
            if "<section" in line:
                level += 1
            if "</section>" in line:
                level -= 1

            if line.startswith(start_tags) or (not line and level == 0):
                output_lines.append(line)
            else:
                output_lines.append(f"<p>{line}</p>")
        return "\n".join(output_lines)

    def _convert(self, replacements: list, string: str):
        converted_string = string
        for rep in replacements:
            converted_string = re.sub(
                rep["pattern"],
                rep["repl"],
                converted_string,
                flags=self._get_flags(rep["flags"]),
            )
        return converted_string

    def _get_flags(self, flags: list) -> int:
        flag_num = 0
        for flag_str in flags:
            flag_num += HTMLConverter.FLAG_MAP[flag_str]
        return flag_num

    def _get_convert_notation(self) -> list:
        notation_path = str(self._reporo_dir / "static" / "data" / "notation.json")
        with open(notation_path, "r", encoding="utf-8") as f:
            parse_notation = json.load(f)
        return parse_notation
