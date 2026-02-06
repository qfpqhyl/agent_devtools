# Agent DevTools

> 面向 Claude Code 的个人开发工具包，提供自定义的 MCP 服务器和技能，增强人工智能驱动的开发工作流程。

## 简介

Agent DevTools 是一个为 Claude Code 设计的扩展工具包，通过提供专业化的技能（Skills）和 MCP 服务器来提升 AI 辅助开发的效率和体验。本项目旨在打造一个可扩展的工具集合，满足各种开发场景的需求。

## 目录结构

```
agent_devtools/
├── devkit-mcp/          # MCP 服务器（待添加）
└── devkit-skills/       # Claude Code 技能集合
    └── base-ui/         # Base UI 组件库技能
        ├── SKILL.md     # 技能定义文件
        ├── scripts/     # 辅助脚本
        ├── references/  # 参考文档
        └── assets/      # 资源文件
```

## 技能 (Skills)

### Base UI

一个专业的 Base UI (@base-ui/react) 组件库技能，提供完整的 API 文档、组件参考和最佳实践指南。

**功能特性：**

- 34+ 个高质量 React 组件的完整文档
- 表单、导航、反馈、布局等多种组件分类
- 无障碍访问 (Accessibility) 最佳实践
- 样式、动画、组合、TypeScript 等指南
- 中英文搜索支持

**组件分类：**

- **表单组件**: Form, Input, Checkbox, Radio, Select, Combobox, Switch, Slider 等
- **导航组件**: Menu, Menubar, Navigation Menu, Tabs
- **反馈组件**: Dialog, Alert Dialog, Popover, Tooltip, Toast, Progress
- **布局组件**: Separator, Scroll Area, Toolbar
- **展开组件**: Accordion, Collapsible

## 安装配置

### 1. 安装 Claude Code

确保已安装 [Claude Code](https://claude.ai/code)，Anthropic 官方的 AI 驱动开发工具。

### 2. 配置技能

将技能目录链接到 Claude Code 的技能目录：

```bash
# 复制或链接技能目录
cp -r devkit-skills/base-ui ~/.claude/skills/
```

或在 Claude Code 配置文件中添加技能路径：

```json
{
  "skillsPath": ["/path/to/agent_devtools/devkit-skills"]
}
```

### 3. 配置 MCP 服务器（待添加）

MCP 服务器配置将在后续版本中提供。

## 使用方法

### Base UI 技能

在 Claude Code 中，直接使用自然语言询问 Base UI 相关问题：

```
# 查询组件 API
"如何使用 Dialog 组件？"
"Checkbox 有哪些 props？"

# 实现功能
"帮我实现一个带有验证的表单"
"创建一个可访问的下拉菜单"

# 样式定制
"如何自定义 Switch 的样式？"
"用 Tailwind 样式化这个 Tabs 组件"
```

### 搜索组件（本地）

使用提供的搜索脚本快速查找组件文档：

```bash
cd devkit-skills/base-ui
python scripts/search.py <query>

# 示例
python scripts/search.py button
python scripts/search.py 表单
python scripts/search.py --list  # 列出所有组件
```

## 开发路线图

- [ ] 添加更多专业技能
- [ ] 开发 MCP 服务器扩展
- [ ] 完善文档和示例
- [ ] 添加测试覆盖

## 贡献

欢迎提交 Issue 和 Pull Request！

## 许可证

MIT License

## 相关资源

- [Claude Code 官方文档](https://claude.ai/code)
- [Base UI 官方文档](https://base-ui.com)
- [MCP 协议规范](https://modelcontextprotocol.io)

---

**Note**: 本项目为个人开发工具包，持续更新中。
