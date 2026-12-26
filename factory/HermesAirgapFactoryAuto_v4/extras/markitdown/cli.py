"""Offline command line for the markitdown copy inside the Hermes airgap bundle.

bin\\markitdown.exe starts this file with the bundle's own Python. It reads local files only,
opens no network connection, never loads third-party markitdown plugins and always writes UTF-8.

Exit codes: 0 converted, 1 conversion failed, 2 wrong usage, 3 the document gave no text.
"""
from __future__ import annotations

import argparse
import codecs
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
IMAGES = {".jpg", ".jpeg", ".png"}
AUDIO = {".wav", ".mp3", ".m4a", ".mp4"}
EXIT_FAILED, EXIT_USAGE, EXIT_EMPTY = 1, 2, 3


def isolate() -> None:
    """Import only from the standard library and this folder."""
    roots = [os.path.normcase(os.path.abspath(p)) for p in (sys.base_prefix, sys.prefix)]

    def ours(entry: str) -> bool:
        path = os.path.normcase(os.path.abspath(entry)) if entry else ""
        return any(path == r or path.startswith(r + os.sep) for r in roots) and "site-packages" not in path

    sys.path[:] = [str(HERE / "compat"), str(HERE / "lib"), *filter(ours, sys.path)]
    local = os.environ.get("LOCALAPPDATA")
    if local and sys.platform == "win32":  # keep the installed app folder free of __pycache__
        sys.pycache_prefix = os.path.join(local, "hermes", "pycache")


def block_network() -> None:
    import socket

    def refuse(*_args, **_kwargs):
        raise OSError("network access is switched off in this offline markitdown")

    socket.socket.connect = refuse
    socket.socket.connect_ex = refuse
    socket.create_connection = refuse
    socket.getaddrinfo = refuse


def note(text: str) -> None:
    sys.stderr.buffer.write(("markitdown: " + text + "\n").encode("utf-8"))
    sys.stderr.buffer.flush()


def local_path(text: str) -> Path:
    if re.match(r"^[A-Za-z][A-Za-z0-9+.-]+:", text):  # two letters or more: a URI, not a drive
        raise ValueError(f"only local files are supported, not {text!r}")
    # Hermes' Git Bash passes /c/Users/... unchanged to Windows programs.
    drive = re.match(r"^/([A-Za-z])(/.*)?$", text) if os.name == "nt" else None
    path = Path(f"{drive[1]}:{drive[2] or '/'}" if drive else text)
    return path


def pages_without_text(path: Path) -> tuple[list[int], int]:
    import pypdfium2

    document = pypdfium2.PdfDocument(path)
    try:
        empty = [i + 1 for i in range(len(document))
                 if not document[i].get_textpage().get_text_bounded().strip()]
        return empty, len(document)
    finally:
        document.close()


def why_empty(suffix: str) -> str:
    if suffix in IMAGES:
        return "images need OCR or a vision model; this tool has neither. Use vision_analyze"
    if suffix in AUDIO:
        return "speech transcription uses an online service and is not included"
    if suffix == ".pdf":
        return "no text layer, probably a scan. Render the pages and use vision_analyze"
    return "the document contains no text"


def convert(converter, path: Path, extension: str | None = None, charset: str | None = None,
            keep_data_uris: bool = False) -> str:
    from markitdown import StreamInfo

    info = StreamInfo(extension=extension, charset=charset) if extension or charset else None
    result = converter.convert_local(str(path), stream_info=info, keep_data_uris=keep_data_uris)
    return result.markdown


def run(paths: list[Path], args) -> int:
    from markitdown import MarkItDown

    converter = MarkItDown(enable_plugins=False)
    worst = 0
    for path in paths:
        suffix = (args.extension or path.suffix).lower()
        try:
            text = convert(converter, path, args.extension, args.charset, args.keep_data_uris)
        except Exception as exc:  # one bad file must not stop a batch
            note(f"FAILED {path}: {type(exc).__name__}: {str(exc).strip()[:600]}")
            worst = worst or EXIT_FAILED
            continue
        if not text.strip():
            note(f"NO TEXT {path}: {why_empty(suffix)}")
            worst = worst or EXIT_EMPTY
            continue
        if suffix == ".pdf":
            try:
                empty, total = pages_without_text(path)
            except Exception as exc:
                note(f"WARNING {path}: could not check for scanned pages ({type(exc).__name__})")
            else:
                if empty:
                    shown = ", ".join(map(str, empty[:30])) + (" ..." if len(empty) > 30 else "")
                    note(f"WARNING {path}: {len(empty)} of {total} pages have no text layer and are "
                         f"MISSING from the output: {shown}")
        if args.out_dir:
            target = args.out_dir / (path.name + ".md")
        else:
            target = args.output
        if target is None:
            sys.stdout.buffer.write(text.encode("utf-8", "replace") + b"\n")
            sys.stdout.buffer.flush()
            continue
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(text.encode("utf-8", "replace") + b"\n")
        except OSError as exc:
            note(f"FAILED cannot write {target}: {exc}")
            worst = worst or EXIT_FAILED
            continue
        note(f"OK {path} -> {target} ({len(text)} characters)")
    return worst


def self_test() -> int:
    """Make small documents in a temporary folder, convert them and check known text."""
    import tempfile

    import openpyxl
    import pptx
    from markitdown import MarkItDown

    converter = MarkItDown(enable_plugins=False)
    failed = 0
    with tempfile.TemporaryDirectory(prefix="markitdown-test-") as temp:
        folder = Path(temp)
        book = openpyxl.Workbook()
        book.active.append(["Sinyal", "Ölçülen"])
        book.active.append(["ÇIKIŞ", "İyi"])
        book.save(folder / "ölçüm.xlsx")
        deck = pptx.Presentation()
        deck.slides.add_slide(deck.slide_layouts[5]).shapes.title.text = "Gözden Geçirme"
        deck.save(folder / "sunum.pptx")
        (folder / "sayfa.html").write_text(
            "<html><meta charset='utf-8'><h1>Başlık</h1><table><tr><th>Ağ</th></tr><tr><td>Kapalı</td></tr></table></html>",
            encoding="utf-8")
        (folder / "liste.csv").write_bytes("Ad;Şehir\nİlk;Çankırı\n".encode("cp1254"))
        (folder / "belge.pdf").write_bytes(_tiny_pdf("Guc karti raporu"))
        _tiny_docx(folder / "şartname.docx")
        for name, wanted in (("ölçüm.xlsx", "| ÇIKIŞ | İyi |"), ("sunum.pptx", "# Gözden Geçirme"),
                             ("sayfa.html", "# Başlık"), ("liste.csv", "Çankırı"),
                             ("belge.pdf", "Guc karti raporu"), ("şartname.docx", "# Şartname")):
            try:
                text = convert(converter, folder / name, charset="cp1254" if name == "liste.csv" else None)
                good = wanted in text
                detail = "" if good else f" (expected {wanted!r}, got {text[:120]!r})"
            except Exception as exc:
                good, detail = False, f" ({type(exc).__name__}: {str(exc)[:300]})"
            failed += not good
            note(f"{'OK  ' if good else 'FAIL'} {name}{detail}")
    note("self-test passed" if not failed else f"self-test: {failed} FAILED")
    return EXIT_FAILED if failed else 0


def _tiny_pdf(text: str) -> bytes:
    stream = f"BT /F1 18 Tf 72 700 Td ({text}) Tj ET".encode("ascii")
    objects = [b"<</Type/Catalog/Pages 2 0 R>>", b"<</Type/Pages/Kids[3 0 R]/Count 1>>",
               b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 612 792]/Contents 4 0 R/Resources<</Font<</F1 5 0 R>>>>>>",
               b"<</Length %d>>stream\n%s\nendstream" % (len(stream), stream),
               b"<</Type/Font/Subtype/Type1/BaseFont/Helvetica>>"]
    out, offsets = bytearray(b"%PDF-1.4\n"), []
    for number, body in enumerate(objects, 1):
        offsets.append(len(out))
        out += b"%d 0 obj\n%s\nendobj\n" % (number, body)
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objects) + 1)
    out += b"".join(b"%010d 00000 n \n" % offset for offset in offsets)
    out += b"trailer<</Size %d/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF\n" % (len(objects) + 1, xref)
    return bytes(out)


def _tiny_docx(path: Path) -> None:
    import zipfile

    w = 'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
    pkg = "http://schemas.openxmlformats.org/package/2006"
    office = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    main = "application/vnd.openxmlformats-officedocument.wordprocessingml"
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("[Content_Types].xml", f'<Types xmlns="{pkg}/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                   f'<Override PartName="/word/document.xml" ContentType="{main}.document.main+xml"/>'
                   f'<Override PartName="/word/styles.xml" ContentType="{main}.styles+xml"/></Types>')
        z.writestr("_rels/.rels", f'<Relationships xmlns="{pkg}/relationships"><Relationship Id="r1" '
                   f'Type="{office}/officeDocument" Target="word/document.xml"/></Relationships>')
        z.writestr("word/_rels/document.xml.rels", f'<Relationships xmlns="{pkg}/relationships"><Relationship '
                   f'Id="r1" Type="{office}/styles" Target="styles.xml"/></Relationships>')
        z.writestr("word/styles.xml", f'<w:styles {w}><w:style w:type="paragraph" w:styleId="Heading1">'
                   '<w:name w:val="heading 1"/></w:style></w:styles>')
        z.writestr("word/document.xml", f'<w:document {w}><w:body><w:p><w:pPr><w:pStyle w:val="Heading1"/>'
                   '</w:pPr><w:r><w:t>Şartname</w:t></w:r></w:p></w:body></w:document>')


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="markitdown", description="Convert local documents to Markdown, offline.",
        epilog="Exit codes: 0 converted, 1 failed, 2 wrong usage, 3 no text in the document.")
    parser.add_argument("files", nargs="*", metavar="FILE")
    parser.add_argument("-o", "--output", metavar="OUT.md", help="write to this file (one input only)")
    parser.add_argument("--out-dir", metavar="DIR", help="write FILE.md for every input into this folder")
    parser.add_argument("-x", "--extension", help="treat the input as this type, e.g. .docx")
    parser.add_argument("-c", "--charset", help="text encoding of the input, e.g. cp1254 for old Turkish files")
    parser.add_argument("--keep-data-uris", action="store_true", help="keep embedded images as base64")
    parser.add_argument("--self-test", action="store_true", help="convert built-in samples and report")
    parser.add_argument("-v", "--version", action="store_true")
    args = parser.parse_args()
    if args.version:
        from importlib.metadata import version

        print(f"markitdown {version('markitdown')} (Hermes airgap, offline)")
        return 0
    if args.self_test:
        return self_test()
    if not args.files:
        parser.error("give at least one FILE")
    if args.output and (len(args.files) > 1 or args.out_dir):
        parser.error("-o takes one input; use --out-dir for several")
    if args.extension:
        args.extension = "." + args.extension.strip().lower().lstrip(".")
    if args.charset:
        try:
            args.charset = codecs.lookup(args.charset.strip()).name
        except LookupError:
            parser.error(f"unknown encoding: {args.charset}")
    try:
        paths = [local_path(f) for f in args.files]
        args.output = local_path(args.output) if args.output else None
        args.out_dir = local_path(args.out_dir) if args.out_dir else None
    except ValueError as exc:
        parser.error(str(exc))
    missing = [str(p) for p in paths if not p.is_file()]
    if missing:
        parser.error("not a file: " + ", ".join(missing))
    targets = [args.out_dir / (p.name + ".md") for p in paths] if args.out_dir else [args.output]
    if len(set(targets)) != len(targets):
        parser.error("two inputs have the same name; convert them into separate folders")
    if {t.resolve() for t in targets if t} & {p.resolve() for p in paths}:
        parser.error("the output would overwrite an input")
    return run(paths, args)


if __name__ == "__main__":
    isolate()
    block_network()
    for stream in (sys.stdout, sys.stderr):  # argparse messages may hold Turkish file names
        stream.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main())
