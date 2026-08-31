# Markdown 转 PDF 自动化指南

## 方案：md-to-pdf-cli（Python）

最轻量级的自动化方案，一条命令完成转换，自动处理所有依赖。

> **⚠️ 中文乱码问题（必读）**
> 本工具默认及多数教程推荐的中文字体名 `Noto Sans CJK SC` 在 Windows 上**并未安装**。
> Chromium 找不到该字体时会退化为 Type3 点阵字体，导致 PDF 里中文变成**黑色方块 / 乱码**。
> **必须显式指定一个本机实际存在、且能被 Chromium 正确内嵌的字体**，推荐 `Microsoft YaHei`（或 `DengXian`）。详见下方「中文乱码」章节。

---

## 安装

```bash
# 推荐使用 uv（更快更可靠）
uv tool install md-to-pdf-cli

# 或使用 pip
pip install md-to-pdf-cli
```

首次运行自动下载 Chromium（约 150MB），无需手动配置。

---

## 基本用法

```bash
# 单文件转换（输出为同名 PDF）
md2pdf convert input.md

# 指定输出路径
md2pdf convert input.md -o output.pdf

# 指定页面大小和边距
md2pdf convert input.md --page-size A4 --margin 2cm

# 关键：显式指定中文字体，避免乱码（Windows 必填）
md2pdf convert input.md --font "Microsoft YaHei"
```

---

## 常用选项

```bash
# 生成目录
md2pdf convert input.md --toc

# 启用数学公式
md2pdf convert input.md --math

# 启用 Mermaid 图表
md2pdf convert input.md --mermaid

# 自定义代码高亮样式
md2pdf convert input.md --code-style monokai

# 自定义中文字体（Windows 推荐 Microsoft YaHei）
md2pdf convert input.md --font "Microsoft YaHei"
```

---

## 配置文件（推荐，一劳永逸）

运行 `md2pdf init` 生成 `md2pdf.toml`，后续转换自动读取。

**关键：在 `[theme]` 中写入 `font_family`，指定本机已安装、能正确内嵌的中文字体**，
这样批量转换无需每次手动加 `--font`，也不会再乱码：

```toml
[output]
page_size = "A4"
margin = "20mm"

[theme]
font_family = "Microsoft YaHei"   # Windows 中文排版：微软雅黑
code_style = "monokai"

[features]
toc = true
```

> 使用指定配置文件：`md2pdf convert input.md -c md2pdf.toml`
>
> 字体备选：`"DengXian"`（等线）。若在 Linux 服务器上转换，改用本机已装的
> `"Noto Sans CJK SC"`（需先 `sudo apt install fonts-noto-cjk`）。

---

## 批量转换

```bash
# 转换当前目录所有 md 文件（配合 md2pdf.toml 使用，乱码已解决）
for f in *.md; do md2pdf convert "$f"; done

# 或使用脚本批量转换到指定目录
mkdir -p pdf_output
for f in *.md; do
  md2pdf convert "$f" -o "pdf_output/${f%.md}.pdf" --font "Microsoft YaHei" --toc
done
```

---

## 常见问题

**转换后中文变成黑色方块 / 乱码？**

根因：默认/推荐的字体名 `Noto Sans CJK SC` 在 Windows 上不存在，Chromium 退化成
Type3 点阵字形（PDF 里有几十上百个 `/Subtype /Type3` 的 fallback 字体）。修复方法：

```bash
# 指定本机实际安装、且可被正确内嵌的字体的全名（不要再用 Noto Sans CJK SC）
md2pdf convert input.md --font "Microsoft YaHei"
```

可用 `fc-list`（Linux）或控制面板「字体」查看本机字体。
校验是否已修复：PDF 里的中文字体应内嵌为 `/Subtype /CIDFontType2` 且带 `/FontFile2`，
而不是大量 `/Subtype /Type3`。

Windows 还是 Win10/Win11 上的备选：`DengXian`（等线）、`SimSun`、`SimHei`。

**在 Linux / macOS 服务器上转换？**

```bash
# Ubuntu/Debian
sudo apt install fonts-noto-cjk
md2pdf convert input.md --font "Noto Sans CJK SC"

# macOS
brew install --cask font-noto-sans-cjk
```

**输出成功但命令行报 `UnicodeEncodeError: 'gbk' codec`？**

这是 Windows 控制台打印勾号 `✓` 时 GBK 编码的显示问题，**PDF 已正常生成、不受影响**。
可在命令前加：

```bash
set PYTHONIOENCODING=utf-8
md2pdf convert input.md --font "Microsoft YaHei"
```

**找不到 Chromium？**
```bash
playwright install chromium
```

---

## 参考

- [GitHub: md-to-pdf-cli](https://github.com/Suyw-0123/md-to-pdf-cli)
