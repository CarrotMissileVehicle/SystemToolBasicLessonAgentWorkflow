# SystemToolBasicLesson

## 项目说明

本仓库为**OUC**夏季学期**系统开发工具基础**课程的作业提供了一套完整的AI工作流

## 目录结构

- `ReportSource/` - 实验报告源文件（Markdown格式）
- `Report/` - 渲染后的PDF报告
- `Scripts/` - 各题目的脚本文件
- `require.txt` - 题目要求（通过让Agent阅读pdf转换而来）
- `practice.md` - 全部课后练习题（通过让Agent爬网页得来）
- `ReportTemplate.md` - 实验报告模板，请自行修改
- `OperationProcess.md` - 详细执行计划

## 使用方法

1. 填写 `OperatingProcess.md` 文件中的远程服务器信息
2. 打开Agent，让Agent参考 `OperatingProcess.md` 执行

## 项目价值与通用性探索

1. 通过先生成md文件再转md是目前看来Agent生成实验报告的最优解， `md-to-pdf-guide.md` 可以快速指导这一过程
2. 通过修改题目内容与 `OperatingProcess.md` 可实现完成其他课程作业，使用Agent（记得安装对应skill）转换文件格式或爬取网页内容可使这一过程事半功倍