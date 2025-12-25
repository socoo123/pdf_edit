#!/usr/bin/env python3
"""
PDF分割工具 - 交互式使用，支持批量分割
用法: python pdf_split.py
"""

from pathlib import Path
from pypdf import PdfReader, PdfWriter


def validate_page_range(reader: PdfReader, start: int, end: int) -> tuple[bool, str]:
    """验证页码范围是否合法"""
    total_pages = len(reader.pages)
    if start < 1 or end > total_pages:
        return False, f"页码超出范围，PDF共{total_pages}页"
    if start > end:
        return False, "起始页不能大于结束页"
    return True, ""


def split_pdf(input_path: str, start: int, end: int, output_name: str) -> bool:
    """分割单个PDF，返回是否成功"""
    try:
        reader = PdfReader(input_path)
        valid, error_msg = validate_page_range(reader, start, end)

        if not valid:
            print(f"  错误: {error_msg}")
            return False

        writer = PdfWriter()
        for i in range(start - 1, end):
            writer.add_page(reader.pages[i])

        input_path_obj = Path(input_path)
        output_path = input_path_obj.parent / f"{output_name}.pdf"
        with open(output_path, "wb") as f:
            writer.write(f)

        print(f"  完成: {output_path}")
        return True

    except Exception as e:
        print(f"  错误: {e}")
        return False


def main():
    print("=== PDF 分割工具 ===\n")

    # 输入PDF路径
    pdf_path = input("请输入PDF路径: ").strip().strip('"').strip("'")
    if not Path(pdf_path).exists():
        print(f"文件不存在: {pdf_path}")
        return

    print(f"已加载: {pdf_path}\n")

    tasks = []

    # 循环添加任务
    while True:
        user_input = input("请输入 起始页 结束页 名称 (如: 1 5 chapter1): ").strip()

        if not user_input:
            print("  输入为空，请重新输入")
            continue

        parts = user_input.split()
        if len(parts) != 3:
            print("  格式错误，请按 '起始页 结束页 名称' 格式输入")
            continue

        try:
            start = int(parts[0])
            end = int(parts[1])
            name = parts[2]
        except ValueError:
            print("  页码必须是数字，请重新输入")
            continue

        # 验证页码
        reader = PdfReader(pdf_path)
        valid, error_msg = validate_page_range(reader, start, end)
        if not valid:
            print(f"  {error_msg}，请重新输入")
            continue

        tasks.append((start, end, name))
        print(f"  已添加任务: 第{start}-{end}页 -> {name}.pdf")

        # 询问是否继续
        while True:
            cont = input("继续添加任务？(y/n): ").strip().lower()
            if cont in ("y", "yes"):
                break
            elif cont in ("n", "no"):
                print()
                # 执行所有任务
                print(f"开始处理 {len(tasks)} 个任务...\n")
                success_count = 0
                for start, end, name in tasks:
                    if split_pdf(pdf_path, start, end, name):
                        success_count += 1
                print(f"\n完成，成功 {success_count}/{len(tasks)} 个")
                return
            else:
                print("  请输入 y 或 n")


if __name__ == "__main__":
    main()
