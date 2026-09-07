# -*- coding: utf-8 -*-
"""md2pdf 输出自检：排查代码块 Type3 字体退化与白字白底问题。

用法：python verify_pdf.py "Report\\xxx.pdf"
通过标准：Type3 字体为 0，且所有近白前景的代码字符都落在深色面板上。
"""
import sys
import pymupdf

path = sys.argv[1] if len(sys.argv) > 1 else "Report/report_q01.pdf"
d = pymupdf.open(path)

# 缺陷A：Type3 点阵字体（无内嵌字形数据→代码块空白）
type3 = 0
for p in d:
    for f in p.get_fonts():
        if f[1] == "Type3":
            type3 += 1
print("Type3 fonts:", type3)

# 缺陷B：monokai 近白前景画在浅色面板上（白字白底→字符不可见）
DPI = 150
checked = 0
bad = 0
for i, p in enumerate(d):
    pix = p.get_pixmap(dpi=DPI)
    w, h, n = pix.width, pix.height, pix.n
    s = pix.samples
    data = p.get_text("dict")
    for blk in data["blocks"]:
        if blk["type"] != 0:
            continue
        for line in blk["lines"]:
            for sp in line["spans"]:
                if not sp["text"].strip():
                    continue
                c = int(sp.get("color", 0))
                r, g, b = (c >> 16) & 255, (c >> 8) & 255, c & 255
                if sp["font"] == "Consolas" and min(r, g, b) > 180:
                    # 该 span 是近白前景（monokai 前景 #f8f8f2），
                    # 在字形上方 4pt 采样面板背景，判断是否为浅色。
                    checked += 1
                    x0, y0, x1, y1 = sp["bbox"]
                    px = int((x0 + 3) * DPI / 72.0)
                    py = int((y0 - 4) * DPI / 72.0)
                    if not (0 <= px < w and 0 <= py < h):
                        continue
                    o = (py * w + px) * n
                    blum = (s[o] + s[o + 1] + s[o + 2]) / 3.0
                    if blum > 150:
                        bad += 1

print("near-white code spans checked:", checked, "| on light background:", bad)
if type3 or bad:
    sys.exit("FAIL: 请检查 md2pdf.toml 是否加载 theme.css（见指南第六节）")
print("OK")