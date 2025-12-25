# PDF 分割工具 (pdf_split)

一个简单实用的 PDF 分割工具，支持在 macOS 环境下将大型 PDF 文件分割成多个小文件。

## 功能特性

- 支持自定义页码范围分割
- 可同时添加多个分割任务
- 批量处理多个分割任务
- 保留原始 PDF 文件（只读操作）
- 纯 Python 实现，依赖简洁

## 环境要求

- **操作系统**: macOS 10.14+ (Ventura, Monterey 等版本均可)
- **Python**: 3.8 或更高版本
- **依赖库**: pypdf

## 安装步骤

### 方式一：通过 Homebrew 安装 Python（推荐）

如果你尚未安装 Python，推荐使用 Homebrew：

```bash
# 1. 安装 Homebrew（如果尚未安装）
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 2. 安装 Python
brew install python

# 3. 验证安装
python3 --version
```

### 方式二：使用系统自带 Python

macOS 自带 Python 3，可直接使用：

```bash
python3 --version
```

### 安装依赖

```bash
# 进入项目目录
cd /path/to/pdf_edit

# 安装 pypdf 库
pip3 install pypdf
```

> **注意**: macOS 默认使用 `pip3` 而不是 `pip`

## 使用方法

### 1. 准备 PDF 文件

将你需要分割的 PDF 文件放到任意位置，记好路径。

### 2. 运行工具

```bash
cd /path/to/pdf_edit
python3 pdf_split.py
```

### 3. 按提示操作

```
=== PDF 分割工具 ===

请输入PDF路径: [拖入PDF文件或输入路径]
已加载: /Users/你的用户名/文档/example.pdf

请输入 起始页 结束页 名称 (如: 1 5 chapter1): [输入格式说明]
```

### 4. 输入格式说明

输入格式为：`起始页 结束页 输出文件名`

示例：
```
1 10 chapter1    # 分割第1-10页，保存为 chapter1.pdf
11 20 chapter2   # 分割第11-20页，保存为 chapter2.pdf
```

### 5. 分割结果

分割后的文件会保存在**原始 PDF 同一目录**下：

```
原始文件: /Users/xxx/文档/example.pdf
输出文件: /Users/xxx/文档/chapter1.pdf
输出文件: /Users/xxx/文档/chapter2.pdf
```

## 完整示例

```
=== PDF 分割工具 ===

请输入PDF路径: /Users/zy/Documents/教程.pdf
已加载: /Users/zy/Documents/教程.pdf

请输入 起始页 结束页 名称 (如: 1 5 chapter1): 1 10 chapter1
  已添加任务: 第1-10页 -> chapter1.pdf
继续添加任务？(y/n): y

请输入 起始页 结束页 名称 (如: 1 5 chapter1): 11 30 chapter2
  已添加任务: 第11-30页 -> chapter2.pdf
继续添加任务？(y/n): n

开始处理 2 个任务...

  完成: /Users/zy/Documents/chapter1.pdf
  完成: /Users/zy/Documents/chapter2.pdf

完成，成功 2/2 个
```

## 常见问题

### Q: 分割后文件打不开？

确保页码范围正确，检查原始 PDF 是否完整。

### Q: 页码从 1 还是 0 开始？

**从 1 开始**。第 1 页就是 PDF 的第一页。

### Q: 可以分割到单独文件夹吗？

当前版本输出到原始文件同一目录。如需独立文件夹，可自行修改代码中的输出路径。

### Q: 原始 PDF 会被修改吗？

**不会**。程序只读取原始文件，所有输出都是新建文件。

### Q: Windows/Linux 能用吗？

本工具使用标准 Python 库，理论上支持所有平台，只需安装 Python 和 pypdf 即可。

## 项目结构

```
pdf_edit/
├── pdf_split.py    # 主程序
└── README.md       # 本文档
```

## 技术栈

- **Python 3**
- **pypdf** - PDF 处理库

## License

MIT License

## 贡献

欢迎提交 Issue 或 Pull Request！
