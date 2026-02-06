#!/usr/bin/env python3
"""
Base UI Component Search Script
快速搜索 Base UI 组件和文档
"""

import os
from pathlib import Path

# 文档索引
DOCS_INDEX = {
    "overview": {
        "quick-start": "Quick start - 快速入门指南",
        "accessibility": "Accessibility - 无障碍访问功能和指南",
        "releases": "Releases - 各版本的更新日志",
        "about": "About Base UI - 库的历史、团队和目标概述"
    },
    "handbook": {
        "styling": "Styling - 如何使用首选样式引擎为 Base UI 组件设置样式",
        "animation": "Animation - Base UI 组件动画指南",
        "composition": "Composition - 将 Base UI 组件与自定义 React 组件组合的指南",
        "customization": "Customization - 自定义 Base UI 组件行为的指南",
        "typescript": "TypeScript - 在 Base UI 中使用 TypeScript 的指南"
    },
    "components": {
        # 表单组件
        "form": "Form - 带有整合错误处理的表单组件",
        "field": "Field - 为表单控件提供标签和验证",
        "fieldset": "Fieldset - 带有可轻松样式化图例的字段集",
        "input": "Input - 输入框组件",
        "checkbox": "Checkbox - 复选框组件",
        "checkbox-group": "Checkbox Group - 为一系列复选框提供共享状态的复选框组",
        "radio": "Radio - 单选按钮组件",
        "number-field": "Number Field - 带有增减按钮和擦除区域的数字字段",
        "select": "Select - 允许在下拉菜单中选择预定义值的选择器",
        "combobox": "Combobox - 渲染输入与预定义项列表组合的组合框",
        "autocomplete": "Autocomplete - 渲染输入和过滤选项列表的自动完成",
        "switch": "Switch - 指示设置开启或关闭的开关组件",
        "slider": "Slider - 类似于范围输入且易于样式的滑块组件",
        "toggle": "Toggle - 显示可以为开或关的两态按钮的切换组件",
        "toggle-group": "Toggle Group - 为一系列切换按钮提供共享状态的切换组",

        # 导航组件
        "menu": "Menu - 在下拉列表中显示操作列表，增强键盘导航的菜单",
        "menubar": "Menubar - 为应用程序提供命令和选项的菜单栏",
        "navigation-menu": "Navigation Menu - 显示用于网站导航的链接和菜单集合",
        "tabs": "Tabs - 标签页组件",
        "breadcrumb": "Breadcrumb - 面包屑导航",

        # 反馈组件
        "dialog": "Dialog - 在整个页面顶部打开的对话框",
        "alert-dialog": "Alert Dialog - 需要用户响应才能继续的警告对话框",
        "popover": "Popover - 显示锚定到按钮的可访问弹出窗口的弹出框",
        "tooltip": "Tooltip - 当元素被悬停或聚焦时出现的工具提示",
        "toast": "Toast - 生成通知的提示组件",
        "progress": "Progress - 显示需要很长时间的任务状态的进度条",
        "meter": "Meter - 提供数值值的图形显示的仪表组件",
        "preview-card": "Preview Card - 当链接被悬停时出现的预览卡，为视障用户显示预览",

        # 布局组件
        "separator": "Separator - 屏幕阅读器可访问的分隔符组件",
        "scroll-area": "Scroll Area - 提供带有自定义滚动条的本地滚动容器的滚动区域",
        "toolbar": "Toolbar - 分组一系列按钮和控件的工具栏",

        # 展开组件
        "accordion": "Accordion - 显示一组带有标题的可折叠面板的手风琴",
        "collapsible": "Collapsible - 显示由按钮控制的面板的可折叠组件",

        # 其他组件
        "avatar": "Avatar - 头像组件",
        "context-menu": "Context Menu - 在右键单击或长按时出现在指针处的上下文菜单"
    },
    "utils": {
        "direction-provider": "Direction Provider - 为 Base UI 组件启用 RTL 行为的方向提供者",
        "use-render": "useRender - 在自定义组件中启用渲染属性的钩子"
    }
}

# 关键词映射
KEYWORD_MAP = {
    # 表单相关
    "form": ["form", "表单", "提交", "验证"],
    "input": ["input", "输入", "文本框"],
    "checkbox": ["checkbox", "复选", "勾选"],
    "radio": ["radio", "单选", "选项"],
    "select": ["select", "选择器", "下拉"],
    "switch": ["switch", "开关", "切换"],
    "slider": ["slider", "滑块", "范围"],
    "number": ["number", "数字", "数值"],

    # 导航相关
    "menu": ["menu", "菜单"],
    "tabs": ["tabs", "标签", "标签页"],
    "navigation": ["navigation", "导航"],

    # 反馈相关
    "dialog": ["dialog", "对话框", "弹窗"],
    "alert": ["alert", "警告", "提示"],
    "popover": ["popover", "弹出"],
    "tooltip": ["tooltip", "提示", "悬浮"],
    "toast": ["toast", "通知", "消息"],
    "progress": ["progress", "进度", "加载"],
    "loading": ["progress", "进度", "加载"],

    # 布局相关
    "separator": ["separator", "分隔", "分割线"],
    "scroll": ["scroll", "滚动", "滚动条"],
    "toolbar": ["toolbar", "工具栏"],

    # 样式和主题
    "style": ["styling", "样式", "css"],
    "animation": ["animation", "动画", "过渡"],
    "theme": ["customization", "主题", "自定义"],

    # 无障碍
    "a11y": ["accessibility", "无障碍", "可访问性", "a11y"],
    "accessibility": ["accessibility", "无障碍", "可访问性"],

    # TypeScript
    "typescript": ["typescript", "ts", "类型"],
    "types": ["typescript", "ts", "类型"],
}


def search_components(query: str) -> dict:
    """
    搜索组件和文档

    Args:
        query: 搜索关键词

    Returns:
        匹配结果字典，按类别分组
    """
    query = query.lower().strip()
    results = {}

    # 直接匹配
    for category, items in DOCS_INDEX.items():
        for key, description in items.items():
            if query in key.lower() or query in description.lower():
                if category not in results:
                    results[category] = {}
                results[category][key] = description

    # 关键词匹配
    for keyword, targets in KEYWORD_MAP.items():
        if query in targets:
            for category, items in DOCS_INDEX.items():
                for key, description in items.items():
                    if keyword in key.lower():
                        if category not in results:
                            results[category] = {}
                        if key not in results[category]:
                            results[category][key] = description

    return results


def list_all_components():
    """列出所有组件"""
    all_components = []
    for category, items in DOCS_INDEX.items():
        for key, description in items.items():
            all_components.append({
                "category": category,
                "key": key,
                "description": description
            })
    return all_components


def get_component_path(category: str, component: str) -> str:
    """
    获取组件文档的路径

    Args:
        category: 类别 (overview, handbook, components, utils)
        component: 组件名称

    Returns:
        文档的绝对路径
    """
    skill_dir = Path(__file__).parent.parent
    return str(skill_dir / "references" / "base-ui-docs" / category / f"{component}.md")


def print_results(results: dict):
    """打印搜索结果"""
    if not results:
        print("❌ 未找到匹配的组件或文档")
        return

    print(f"\n✅ 找到 {sum(len(items) for items in results.values())} 个匹配结果:\n")

    for category, items in results.items():
        print(f"📁 {category.upper()}")
        for key, description in items.items():
            print(f"   • {key}: {description}")
        print()


def main():
    """主函数"""
    import sys

    if len(sys.argv) < 2:
        print("📦 Base UI Component Search\n")
        print("用法:")
        print("  python search.py <query>     - 搜索组件或文档")
        print("  python search.py --list      - 列出所有组件")
        print("  python search.py --cat <类别> - 列出指定类别的所有组件\n")
        print("示例:")
        print("  python search.py button")
        print("  python search.py 表单")
        print("  python search.py --list")
        print("  python search.py --cat components")
        return

    arg = sys.argv[1]

    if arg == "--list":
        components = list_all_components()
        print(f"\n📦 Base UI 所有组件和文档 (共 {len(components)} 个):\n")
        for comp in components:
            print(f"  [{comp['category']}] {comp['key']}: {comp['description']}")
        print()

    elif arg == "--cat":
        if len(sys.argv) < 3:
            print("❌ 请指定类别: overview, handbook, components, utils")
            return
        category = sys.argv[2].lower()
        if category not in DOCS_INDEX:
            print(f"❌ 无效的类别: {category}")
            print(f"   有效类别: {', '.join(DOCS_INDEX.keys())}")
            return

        print(f"\n📁 {category.upper()}:\n")
        for key, description in DOCS_INDEX[category].items():
            print(f"   • {key}: {description}")
        print()

    else:
        query = " ".join(sys.argv[1:])
        results = search_components(query)
        print_results(results)


if __name__ == "__main__":
    main()
