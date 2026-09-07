# Markdown 渲染 PDF 指南（实际执行流程详解）

本文档结合本项目实际运作方式（Windows 本地 + 远程 Ubuntu 服务器），详细讲解把
Markdown 实验报告渲染为 PDF 的每一步。所有命令均在 **Windows 本地**执行。

---

## 一、整体流程概览

```
实验报告.md (ReportSource/)
        │  1. md2pdf 命令行转换
        ▼
实验报告.pdf (Report/)
        │  2. git 提交
        ▼
完成该题/该次练习的提交
```

要点：**md 源文件与 PDF 分离存放**（源在 `ReportSource/`，成品在 `Report/`），
每题/每次练习转换一次并随 git 提交。

---

## 二、使用的工具

- **工具**：`md-to-pdf-cli`（Python），命令名 `md2pdf`
- **底层渲染**：md-to-pdf-cli 内部依赖 Playwright 启动 Chromium，把 Markdown 渲染成网页再打印为 PDF
- **安装方式**：`uv tool install md-to-pdf-cli`（或 `pip install md-to-pdf-cli`），首次运行自动下载 Chromium

---

## 三、详细执行步骤

### 步骤1：确认本地工具可用

```bash
md2pdf --help
```

若能列出子命令（`convert` 等）说明就绪。

### 步骤2：执行转换命令

项目中每次渲染实验报告都用同一条命令，**且必须在项目根目录执行**（这样 md2pdf
会自动加载根目录的 `md2pdf.toml` 和 `theme.css`，见第五节）：

```bash
# 转换到指定 PDF 路径（本项目必须 -o，因为目标目录/文件名不同）
set PYTHONIOENCODING=utf-8
E:\Python\Scripts\md2pdf.exe convert "ReportSource\实验报告_第6题.md" \
    -o "Report\实验报告_第6题.pdf" \
    --font "Microsoft YaHei"
```

**逐项解释：**
- `set PYTHONIOENCODING=utf-8`：把控制台编码设为 UTF-8。不加的话，Windows 默认 GBK 控制台打印 `✓` 报错码时会报 `UnicodeEncodeError: 'gbk' codec`（**只是显示问题，PDF 仍能生成**，但统一加上更干净）。
- `E:\Python\Scripts\md2pdf.exe`：`md2pdf` 的可执行文件所在完整路径（若已加入 PATH 可写 `md2pdf`）。
- `convert`：子命令，表示执行 Markdown→PDF 转换。
- 两个路径都要用双引号包（含中文文件名）。
- `--font "Microsoft YaHei"`：**指定中文字体，防止乱码**（详见第五节，本项目必填）。
- **务必在项目根目录执行**：md2pdf 会从当前目录自动加载 `md2pdf.toml`
  （配置了 `font_family`、`code_style`、`[theme].css = ["theme.css"]`）。
  漏掉 `theme.css` 会导致代码块空白/缺字，见第六节。
- 命令行加 `--font "Microsoft YaHei"` 是为了显式兜底；
  若已配置在 toml 里，这一个参数也可省略（CLI 优先于配置文件）。

### 步骤3：确认转换结果

转换成功会输出一行含 `✓` 的提示，随后在 `Report\实验报告_第6题.pdf` 生成 PDF 文件。

```bash
dir "Report\实验报告_第6题.pdf"
```

能列出文件即成功。随后可用阅读器打开检查三件事：
1. 中文是否正常、无乱码；
2. 代码块内容是否完整可见（字体 + 配色，详见第六节）；
3. 排版是否完整（表格、标题层级、目录）。

> 自动化体检（可选）——用 PyMuPDF 检查字体与代码块配色，可运行附在文档末尾的
> `verify_pdf.py`（见「附：渲染自检脚本」）。

### 步骤4：随 git 一并提交

有问题则改 md 后重转；没问题则把 **md 源 + PDF** 一起加入本阶段的提交：

```bash
git add -f "ReportSource\实验报告_第6题.md" "Report\实验报告_第6题.pdf" "Scripts/q06/"
git commit -m "完成第6题"
```

> `-f` 用于确保加入（报告文件名含中文，规范一致则不强求）。每次完成一道题或一次课后练习都要提交一次。

---

## 四、批量/多文件转换

若一次完成多份报告（如课后练习同时交付），可循环处理：

```bash
set PYTHONIOENCODING=utf-8
mkdir -p Report
for /f "tokens=*" %f in ('dir /b ReportSource\*.md') do (
  md2pdf convert "ReportSource\%f" -o "Report\%~nf.pdf" --font "Microsoft YaHei"
)
```

> 在 cmd 批处理中 `%~nf` 取不含扩展名的文件名。本项目根目录已配置
> `md2pdf.toml`（含 `[theme].font_family = "Microsoft YaHei"`），
> 且 `[theme].css = ["theme.css"]` 已解决代码块渲染问题，因此循环中可省略
> `--font "Microsoft YaHei"`（保留也无害）。批量转换同样必须在项目根目录执行，
> 才会加载该配置（详见第五、六节）。

---

## 五、中文乱码问题（本项目最关键的坑）

### 现象
默认或多数教程推荐的字体名 `Noto Sans CJK SC` 在 Windows **并没有安装**。Chromium 找不到
该字体时会退化为 Type3 点阵字体，导致 PDF 中中文变成黑色方块 / 乱码。

### 判断方法
- 打开 PDF「文件→属性→字体」，若出现大量 `/Subtype /Type3`，即为乱码 fallback；
- 正确内嵌则应看到 `/Subtype /CIDFontType2` 且带 `/FontFile2` 的中文字体。

### 根治办法
显式指定本机**实际存在**、且能被 Chromium 正确内嵌的字体全名，推荐 `Microsoft YaHei`：

```bash
md2pdf convert 输入.md -o 输出.pdf --font "Microsoft YaHei"
```

备选中文字体（Windows）：`DengXian`（等线）、`SimSun`、`SimHei`。
若在 Linux 服务器上做转换，需先 `sudo apt install fonts-noto-cjk` 再
`--font "Noto Sans CJK SC"`。

---

## 六、代码块渲染问题（空白/大面积缺字）——本项目踩过的坑

### 现象
PDF 中**正文正常，但代码块里字符大面积缺失/空白，仅个别字符可见**。

### 原因（两个独立缺陷叠加，须同时排查）

#### 缺陷A：等宽字体 range 依赖系统字体，找不到即退化为 Type3
内置主题把代码字体的 CSS 变量写成：
`--md2pdf-mono: "JetBrains Mono", "Fira Code", "Cascadia Code", "Noto Sans Mono CJK TC", "Sarasa Mono TC", monospace;`

本机这些字体大多没装；即使装了（如 Cascadia Code 为可变字体），Chromium 打印时
也可能嵌入失败。最终 Chromium 用 Type3 点阵字体兜底，内嵌字形数据为空，
阅读器里表现为"代码块空白/缺字"。

**判断**：用 PyMuPDF 查看 PDF 内嵌字体，代码块区出现 `/Subtype /Type3`
（`basefont` 为空、无 `FontFile2`）即为缺陷A。

#### 缺陷B：monokai 配色画在浅色面板上 → 白字白底
`code_style = "monokai"` 是**深色面板**配色方案（前景 `#f8f8f2` 近白、
背景 `#272822` 深灰）。但内置主题把 `pre` 背景设为浅色
`--md2pdf-code-bg = #f6f8fa`，**且未覆盖前景色**。结果代码字符以近白色画在
近白色背景上，肉眼几乎不可见——恰好表现为"大量缺字、只有带高亮色的 token
（绿色 `printf`、黄色字符串等）隐约可见"。

**判断**：用 PyMuPDF 提取代码行 span 颜色，若普遍为 `rgb(248,248,242)`
（monokai 前景）而代码块背景是浅色，即为缺陷B。

### 根治办法：项目根的 `theme.css` + `md2pdf.toml`

项目根目录已备好两个文件，**缺一不可**：

`md2pdf.toml`：
```toml
[output]
page_size = "A4"
margin = "20mm"

[theme]
font_family = "Microsoft YaHei"
code_style = "monokai"
css = ["theme.css"]

[features]
toc = true
```

`theme.css`（同时解决缺陷A 和缺陷B）：
```css
/* md2pdf 主题覆盖（本地 Windows 专用） */
:root {
  --md2pdf-mono: "Consolas", "Courier New", "Microsoft YaHei", monospace;
}
code, kbd, samp {
  font-family: var(--md2pdf-mono);
}
pre.highlight {
  background: #272822;   /* monokai 深色面板，防止白字白底 */
  color: #f8f8f2;
}
pre.highlight code {
  color: inherit;
}
pre.highlight, pre:not(.mermaid) {
  border-color: #272822;
}
```

要点：
- 缺陷A 靠 `--md2pdf-mono` 覆盖为**本机已安装的静态等宽字体** `Consolas`
  （Cascadia Code 虽是微软字体且可能已装，但可变字体会被 Chromium 嵌入失败，
  慎用；Consolas / Courier New 为静态 TrueType，稳定可内嵌）。
- 缺陷B 靠把 `pre.highlight` 背景恢复为 monokai 原始深色 `#272822`。
  备选方案：把 `code_style` 改成浅色风格（如 `default`），前景变深色后
  也能在浅色面板上显示；若改风格，`pre.highlight` 的覆盖就不需要了。
- 重新生成命令不变，但**必须在项目根目录跑**，确保 toml 的
  `css = ["theme.css"]` 被加载。

### 验证
1. 阅读器打开代码块：深色面板上浅色代码清晰可读。
2. 自动化体检（推荐每次渲染后跑一遍）：

```bash
set PYTHONIOENCODING=utf-8
python verify_pdf.py "Report\实验报告_第6题.pdf"
```

输出 `Type3 fonts: 0`、代码块区域存在明显的深浅对比即为通过。
脚本见文末「附：渲染自检脚本」。

---

## 七、本项目实际使用结论

1. 每份实验报告都写在 `ReportSource\实验报告_第X题.md`（或 `实验报告_课后练习X.md`）。
2. 用 `md2pdf convert ... --font "Microsoft YaHei"` 渲染到 `Report\` 同名 PDF。
3. 生成后随 md、脚本一起 `git add` 并提交，完成一次交付。
4. 全程在 Windows 本地执行（渲染不依赖远程服务器，远程只负责执行命令/脚本）。

---

## 附：渲染自检脚本

把以下内容保存为项目根的 `verify_pdf.py`（已安装 `pymupdf` 环境），
每次渲染后运行可自动排查第六节的两个缺陷：

```python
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
```

要点：`min(r,g,b) > 180` 用于识别接近白色的前景（monokai 前景为
`rgb(248,248,242)`），其背景应为深色 `#272822`；若同时检测到 Type3，
说明字体栈未正确覆盖。

---

## 参考

- 工具：`md-to-pdf-cli`（`https://github.com/Suyw-0123/md-to-pdf-cli`）
- 底层：Playwright + Chromium 打印渲染
- 自检：PyMuPDF（pymupdf）
