# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

这是一个基于 Python 的动态链式选择流程框架，专为创建交互式命令行菜单而设计。项目采用单节点架构，使用 curses 库提供终端用户界面。

## 常用命令

### 运行示例
```bash
# 运行主示例程序（包含3个演示示例）
python example_single_node.py

# 或使用 Python 3
python3 example_single_node.py
```

### 清理编译缓存
```bash
# 清理 Python 编译缓存
find . -name "*.pyc" -delete
find . -name "__pycache__" -type d -exec rm -rf {} +
```

## 核心架构

### 主要组件
- **Choice 类**: 管理选择项名称和回调函数 (dynamic_chain_framework.py:12)
- **Node 类**: 管理节点和所有选择项 (dynamic_chain_framework.py:20)
- **DynamicFramework 类**: 核心框架，负责节点栈管理和流程控制 (dynamic_chain_framework.py:42)

### 关键设计模式
1. **单节点架构**: 所有操作都围绕当前活动节点展开
2. **回调驱动**: 用户选择通过回调函数处理，支持动态菜单生成
3. **栈式导航**: 使用 `node_stack` 管理导航历史，支持返回功能 (dynamic_chain_framework.py:46)
4. **上下文管理**: 通过 `context` 字典维护选择历史和状态 (dynamic_chain_framework.py:48)

### 流程控制机制
- `push_node()`: 将新节点推入栈，设为当前节点 (dynamic_chain_framework.py:65)
- `pop_node()`: 弹出栈顶节点，返回上一层级 (dynamic_chain_framework.py:77)
- `next()`: 继续执行流程，显示当前节点菜单 (dynamic_chain_framework.py:106)

## 开发指南

### 创建基本流程
```python
from dynamic_chain_framework import DynamicFramework, Node

# 创建框架实例
framework = DynamicFramework()

# 创建初始节点
start_node = framework.create_node("主菜单")

# 添加选择项
def my_callback(node: Node, choice: Choice):
    # 处理选择逻辑
    new_node = framework.create_node("子菜单")
    framework.push_node(new_node)
    framework.next()  # 继续流程

start_node.add_choice("选项名称", my_callback)

# 启动框架
framework.start(start_node)
```

### 动态菜单生成
在回调函数中根据用户选择动态创建新节点和选项，参见 `example_single_node.py:108` 的示例2。

### 终止流程
- 在回调中不调用 `framework.next()` 即可结束流程
- 用户也可以按 'q' 键随时退出

## 用户界面特性

### 键盘操作
- **↑↓**: 导航选择
- **Enter**: 确认选择
- **q**: 退出程序
- **b**: 返回上一节点（当有历史栈时）

### 颜色主题
框架使用 curses 颜色对增强用户体验：
- 高亮选择: 黑底白字 (curses.color_pair(1))
- 标题: 蓝底白字 (curses.color_pair(2))
- 描述信息: 青色 (curses.color_pair(3))
- 栈信息: 绿色 (curses.color_pair(4))

## 依赖要求

- Python 3.x（支持 curses 模块）
- 仅使用 Python 标准库，无外部依赖

## 测试和验证

项目通过示例文件进行功能验证：
- 示例1: 基本工作流程演示
- 示例2: 动态菜单生成演示
- 示例3: 支持返回功能的复杂工作流程

运行示例以验证框架功能正常：
```bash
python example_single_node.py
```