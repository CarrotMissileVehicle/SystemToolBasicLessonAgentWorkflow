# 系统开发工具基础 - 执行表

## 远程服务器信息

- **Host:** 192.168.79.130
- **Username:** joe
- **Password:** Zyj@070505

## 目录结构

```
ProjectDirectory\
├── ReportSource\          # 实验报告源文件（.md）
├── Report\                # 渲染后的PDF报告
├── Scripts\               # 脚本文件
│   ├── q01\               # 第1题脚本
│   ├── q02\               # 第2题脚本
│   └── ...
└── OperatingProcess.md    # 本文档
```

## 实验报告书写流程

1. 请先阅读 `ReportTemplate.md` ，这是实验报告模板，再去以此书写实验报告
2. 写完md版实验报告后请阅读 `md-to-pdf-guide.md` ，里面记录了md转pdf文件的方法，将其转为pdf并放入Report文件夹中
3. **必须将md文件转换为PDF**：每完成一道题目或课后练习后，必须使用 `md2pdf` 命令将实验报告转换为PDF格式，并保存到 `Report/` 目录下

## 题目要求

请浏览 `require.txt` 文件获取所有题目的详细要求和执行步骤。

## 通用执行命令

### 连接远程服务器
```bash
ssh [Username]@[Host]
```

### 创建目录结构
```bash
mkdir -p ReportSource Scripts/q01 Scripts/q02 ... Scripts/q16
```

---

## 注意事项

1. 所有操作在远程Ubuntu服务器上执行
2. 每完成4道，即一周的题目后需要完成`practice.md`中的10道题作为课后练习，注意需按顺序完成且不能重复
3. 每完成一题或一次课后练习立即编写一份实验报告
4. 实验报告只需记录执行的命令和输出结果
5. 所有代码无需添加注释，尽可能简洁
6. 脚本文件保存在Scripts/对应题号/目录下
7. PDF报告保存在Report/目录下
8. 保持报告格式一致
9. 记录所有错误和解决方案
10. **每完成一个题目或一次课后练习后提交一次git**
