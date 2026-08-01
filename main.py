import os
from sys import argv
from pathlib import Path
from watchfiles import watch, Change
from modules import DocumentParser, HTMLGenerator, PDFGenerator


def success(message: str):
    print(f"\033[32m{message}\033[0m")


def error(message: str):
    print(f"\033[31m{message}\033[0m")


def info(message: str):
    print(f"\033[36m{message}\033[0m")


def main(filename: str, idx: int):
    try:
        print(f"[{idx}] レポート作成中...")
        dp = DocumentParser.DocumentParser()
        format_, rendering_data = dp.parse_document(filename)

        hg = HTMLGenerator.HTMLGenerator()
        html = hg.generate_html(format_, rendering_data)

        log_path = r"C:\workspace\programming\python\reporo\log\log.html"
        with open(log_path, "w", encoding="utf-8") as f:
            f.write(html)

        pg = PDFGenerator.PDFGenerator()
        pg.generate_pdf(format_, rendering_data["name"], html)

        success(f"[{idx}] レポートの作成に成功しました！")
    except Exception as e:
        error(f"[{idx}] レポートの作成に失敗しました\n{e}")


def monitoring():
    current_dir = Path(__file__).resolve().parent
    watch_dir = str(current_dir / "documents")

    info("監視を開始しました")

    i = 0
    try:
        for changes in watch(watch_dir):
            i += 1
            for change_type, file_path in changes:
                if change_type != Change.modified:
                    continue
                if not file_path.endswith(".txt"):
                    continue
                filename = os.path.splitext(os.path.basename(file_path))[0]
                main(filename, i)
    except KeyboardInterrupt:
        info("監視を終了しました")


if len(argv) == 2:
    main(argv[1])
else:
    monitoring()
