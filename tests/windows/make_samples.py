"""Write small Turkish sample documents for Test-Markitdown.ps1 (python-pptx/openpyxl from the bundle)."""
import sys
from pathlib import Path

out = Path(sys.argv[2])
sys.path.insert(0, str(Path(sys.argv[1]) / "extras" / "markitdown" / "lib"))
import openpyxl  # noqa: E402
import pptx  # noqa: E402
from pptx.util import Inches  # noqa: E402

out.mkdir(parents=True, exist_ok=True)
book = openpyxl.Workbook()
book.active.title = "Ölçüm"
for row in (["Kanal", "Değer"], ["GÜÇ", 12.5], ["IŞIK", 3]):
    book.active.append(row)
book.save(out / "ölçüm sonuçları.xlsx")
deck = pptx.Presentation()
slide = deck.slides.add_slide(deck.slide_layouts[5])
slide.shapes.title.text = "Tasarım Gözden Geçirme"
table = slide.shapes.add_table(2, 2, Inches(1), Inches(2), Inches(5), Inches(1)).table
for r, row in enumerate((("Madde", "Durum"), ("PCIe eğitimi", "Açık"))):
    for c, text in enumerate(row):
        table.cell(r, c).text = text
slide.notes_slide.notes_text_frame.text = "Konuşmacı notu: süreyi aşma"
deck.save(out / "sunum İĞÜŞ.pptx")
(out / "eski liste.csv").write_bytes("Ad,Şehir\nİlker,Çankırı\nIşıl,Muğla\n".encode("cp1254"))
