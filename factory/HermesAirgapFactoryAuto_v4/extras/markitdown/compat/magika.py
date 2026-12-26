"""Small local stand-in for the `magika` package that markitdown imports.

markitdown asks Magika only "what kind of file is this?". The real package runs a neural
model through onnxruntime. That is not shipped here, for two reasons:
  * onnxruntime.dll needs msvcp140.dll and msvcp140_1.dll. The Hermes bundle does not carry
    them, so it would work only where the Visual C++ runtime is already installed.
  * Official onnxruntime Windows builds have telemetry switched on by default.
This module answers the same question from file signatures and a UTF-8/charset look at the
start of the file. Only the attributes markitdown reads are provided.
"""
from __future__ import annotations

import io
import zipfile
from types import SimpleNamespace

_SAMPLE = 64 * 1024
_ZIP_KINDS = (  # first member prefix that identifies the package
    ("word/", "docx", "application/vnd.openxmlformats-officedocument.wordprocessingml.document"),
    ("xl/", "xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"),
    ("ppt/", "pptx", "application/vnd.openxmlformats-officedocument.presentationml.presentation"),
)
_BINARY = (
    (b"%PDF-", "pdf", "application/pdf"),
    (b"\x89PNG\r\n\x1a\n", "png", "image/png"),
    (b"\xff\xd8\xff", "jpeg", "image/jpeg"),
)


def _answer(label, mime="application/octet-stream", extensions=(), is_text=False):
    output = SimpleNamespace(label=label, mime_type=mime, extensions=list(extensions), is_text=is_text)
    return SimpleNamespace(status="ok", prediction=SimpleNamespace(output=output))


def _zip_kind(stream):
    try:
        with zipfile.ZipFile(stream) as archive:
            names = archive.namelist()
            if "mimetype" in names and archive.read("mimetype").strip() == b"application/epub+zip":
                return _answer("epub", "application/epub+zip", ["epub"])
    except (zipfile.BadZipFile, OSError, RuntimeError, NotImplementedError):
        return _answer("unknown")
    for prefix, label, mime in _ZIP_KINDS:
        if any(name.startswith(prefix) for name in names):
            return _answer(label, mime, [label])
    return _answer("zip", "application/zip", ["zip"])


def _ole_kind(stream):
    import olefile

    try:
        with olefile.OleFileIO(stream) as ole:
            if ole.exists("__properties_version1.0"):
                return _answer("msg", "application/vnd.ms-outlook", ["msg"])
            if ole.exists("Workbook") or ole.exists("Book"):
                return _answer("xls", "application/vnd.ms-excel", ["xls"])
    except OSError:
        pass
    return _answer("unknown")


def _looks_like_json(head):
    rest = head[1:].lstrip()
    return rest[:1] in (b'"', b"{", b"[", b"}", b"]") or rest[:1].isdigit()


def _looks_like_csv(sample):
    """The same non-zero number of one delimiter in each of the first complete lines."""
    lines = [line for line in sample.splitlines()[:6] if line.strip()][:5]
    if len(lines) < 2:
        return False
    return any(lines[0].count(d) and len({line.count(d) for line in lines}) == 1 for d in (b",", b";", b"\t"))


def _text_kind(sample):
    if b"\x00" in sample and not sample.startswith((b"\xff\xfe", b"\xfe\xff")):
        return _answer("unknown")
    head = sample.lstrip(b"\xef\xbb\xbf \t\r\n")[:512].lower()
    if head.startswith((b"<!doctype html", b"<html")):
        return _answer("html", "text/html", ["html", "htm"], True)
    if head.startswith((b"<?xml", b"<rss", b"<feed")):
        return _answer("xml", "text/xml", ["xml"], True)
    try:
        sample.decode("utf-8")
    except UnicodeDecodeError as exc:
        # A character cut at the end of the sample is still UTF-8 text.
        if len(sample) - exc.start > 3:
            from charset_normalizer import from_bytes

            if from_bytes(sample).best() is None:
                return _answer("unknown")
    if head.startswith((b"{", b"[")) and _looks_like_json(head):
        if b'"nbformat"' in sample or b'"cell_type"' in sample:
            return _answer("ipynb", "application/json", ["ipynb"], True)
        return _answer("json", "application/json", ["json"], True)
    if _looks_like_csv(sample):
        return _answer("csv", "text/csv", ["csv"], True)
    return _answer("txt", "text/plain", ["txt"], True)


class Magika:
    def __init__(self, *args, **kwargs):
        pass

    def identify_stream(self, stream):
        start = stream.tell()
        try:
            sample = stream.read(_SAMPLE)
            if not sample:
                return _answer("empty", "inode/x-empty")
            for signature, label, mime in _BINARY:
                if sample.startswith(signature):
                    return _answer(label, mime, [label, "jpg"] if label == "jpeg" else [label])
            if sample.startswith(b"PK\x03\x04") or sample.startswith(b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"):
                stream.seek(start)
                whole = io.BytesIO(stream.read())
                return _zip_kind(whole) if sample.startswith(b"PK") else _ole_kind(whole)
            return _text_kind(sample)
        finally:
            stream.seek(start)
