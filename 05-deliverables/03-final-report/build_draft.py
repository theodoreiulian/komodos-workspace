"""Build the editable Final Report from draft.md with python-docx."""

import re
from pathlib import Path

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[2]
SOURCE = Path(__file__).with_name("draft.md")
OUTPUT = ROOT / "output" / "docx" / "Komodos_Final_Report_Draft.docx"
FONT = "Times New Roman"
COLUMN_WIDTHS = {
    5: (1.63, 2.26, 0.96, 1.01, 0.64),
    4: (2.24, 1.20, 1.53, 1.53),
    3: (3.15, 1.675, 1.675),
}


def element(tag, attributes=()):
    node = OxmlElement(f"w:{tag}")
    for name, value in attributes:
        node.set(qn(f"w:{name}"), str(value))
    return node


def set_style(document, name, *, leading=24, after=6, bold=False, italic=False):
    styles = document.styles
    style = styles[name] if name in styles else styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    if name != "Normal":
        style.base_style = styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(12)
    style.font.color.rgb = RGBColor.from_string("000000")
    style.font.bold = bold
    style.font.italic = italic
    fonts = style.element.get_or_add_rPr().rFonts
    for variant in ("ascii", "hAnsi", "eastAsia", "cs"):
        fonts.set(qn(f"w:{variant}"), FONT)
    for theme in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        fonts.attrib.pop(qn(f"w:{theme}"), None)
    paragraph = style.paragraph_format
    paragraph.line_spacing = Pt(leading)
    paragraph.space_before = Pt(0)
    paragraph.space_after = Pt(after)
    paragraph.keep_with_next = False
    paragraph.keep_together = False
    paragraph.widow_control = True
    return style


def setup(document):
    section = document.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = section.bottom_margin = Inches(1)
    section.left_margin = section.right_margin = Inches(1)
    section.footer_distance = Inches(0.5)

    set_style(document, "Normal")
    title = set_style(document, "Title", after=12, bold=True)
    title_properties = title.element.get_or_add_pPr()
    border = title_properties.find(qn("w:pBdr"))
    if border is not None:
        title_properties.remove(border)
    set_style(document, "Cover Line", after=0)
    set_style(document, "Heading 1", after=8, bold=True).paragraph_format.keep_with_next = True
    set_style(document, "Table Caption", leading=15, after=3).paragraph_format.keep_with_next = True
    set_style(document, "Table Text", leading=14, after=0)
    note = set_style(document, "Table Note", after=6)
    note.paragraph_format.space_before = Pt(4)
    quote = set_style(document, "Sponsor Quote", after=10)
    quote.paragraph_format.left_indent = Inches(0.30)
    quote.paragraph_format.right_indent = Inches(0.20)
    ref = set_style(document, "Reference Entry", after=0)
    ref.paragraph_format.left_indent = Inches(0.5)
    ref.paragraph_format.first_line_indent = Inches(-0.5)
    ref.paragraph_format.keep_together = True
    set_style(document, "Footer", leading=14, after=0)
    footer = section.footer.paragraphs[0]
    footer.style = "Footer"
    footer.alignment = WD_ALIGN_PARAGRAPH.LEFT
    field = element("fldSimple", (("instr", "PAGE"),))
    field_run = element("r")
    field_text = element("t")
    field_text.text = "1"
    field_run.append(field_text)
    field.append(field_run)
    footer._p.append(field)

    document.core_properties.title = "Komodos Final Report"
    document.core_properties.subject = "Investment Recommendation for Laura Gao"
    document.core_properties.author = "Komodos"


def write_inline(paragraph, text, *, bold=False):
    for part in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text):
        if not part:
            continue
        is_bold = part.startswith("**") and part.endswith("**")
        is_italic = not is_bold and part.startswith("*") and part.endswith("*")
        run = paragraph.add_run(part[2:-2] if is_bold else part[1:-1] if is_italic else part)
        if is_bold or bold:
            run.bold = True
        if is_italic:
            run.italic = True


def add_paragraph(document, text, style="Normal"):
    paragraph = document.add_paragraph(style=style)
    write_inline(paragraph, text)
    return paragraph


def add_table(document, block):
    items = [line.strip().strip("|").split("|") for line in block.splitlines()]
    align_right = [marker.strip().endswith(":") for marker in items.pop(1)]
    widths = COLUMN_WIDTHS[len(items[0])]
    table = document.add_table(rows=len(items), cols=len(widths))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    for column, width in zip(table.columns, widths):
        column.width = Inches(width)

    borders = element("tblBorders")
    for edge in ("top", "bottom", "insideH"):
        borders.append(element(edge, (("val", "single"), ("sz", 4), ("color", "B4BAC2"))))
    table._tbl.tblPr.append(borders)
    padding = element("tblCellMar")
    for edge, amount in (("top", 28), ("bottom", 28), ("left", 60), ("right", 60)):
        padding.append(element(edge, (("w", amount), ("type", "dxa"))))
    table._tbl.tblPr.append(padding)

    for index, (row, values) in enumerate(zip(table.rows, items)):
        properties = row._tr.get_or_add_trPr()
        properties.append(element("cantSplit"))
        if index == 0:
            properties.append(element("tblHeader"))
        for cell, value, width, right in zip(row.cells, values, widths, align_right):
            cell.width = Inches(width)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            paragraph = cell.paragraphs[0]
            paragraph.style = "Table Text"
            paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT if right else WD_ALIGN_PARAGRAPH.LEFT
            write_inline(paragraph, value.strip(), bold=index == 0)
            if index == 0:
                cell._tc.get_or_add_tcPr().append(element("shd", (("fill", "E7EAEE"),)))


def render_cover(document, blocks):
    for index, block in enumerate(blocks):
        title = block.lstrip("# ") if block.startswith("#") else block
        style = "Title" if index == 0 else "Cover Line"
        paragraph = add_paragraph(document, title, style)
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        if index == 0:
            paragraph.paragraph_format.space_before = Pt(132)
        if index in (1, 2):
            paragraph.paragraph_format.space_after = Pt(12)
        if block.startswith(("Advisor", "December")):
            paragraph.paragraph_format.space_before = Pt(12)


def render_page(document, blocks):
    heading, *body = blocks
    title = add_paragraph(document, heading.removeprefix("# "), "Heading 1")
    title.paragraph_format.page_break_before = True
    for block in body:
        if block.startswith("|"):
            add_table(document, block)
        elif block.startswith("**Table "):
            for line in block.splitlines():
                add_paragraph(document, line, "Table Caption")
        elif block.startswith("*Note.*"):
            add_paragraph(document, block, "Table Note")
        elif block.startswith("> "):
            add_paragraph(document, block.removeprefix("> "), "Sponsor Quote")
        else:
            style = "Reference Entry" if heading.startswith("# References") else "Normal"
            add_paragraph(document, " ".join(block.splitlines()), style)


def main():
    document = Document()
    setup(document)
    pages = [page.strip().split("\n\n") for page in SOURCE.read_text().split("<!-- page -->")]
    render_cover(document, pages[0])
    for page in pages[1:]:
        render_page(document, page)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    document.save(OUTPUT)
    print(OUTPUT)


if __name__ == "__main__":
    main()
