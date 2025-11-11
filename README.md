# 动态链式选择流程框架

一个专为创建交互式命令行菜单而设计的Python框架，基于单节点架构和动态选项生成。

## 特性

- 🎯 **单节点架构** - 简洁的设计，易于理解和维护
- 🔄 **动态菜单** - 根据用户选择实时生成菜单选项
- 🔙 **导航支持** - 支持返回上一级菜单
- 🎨 **彩色界面** - 基于 curses 的美观终端界面
- 📚 **零依赖** - 仅使用Python标准库
- 📝 **选择历史** - 自动记录用户的操作路径

## 快速开始

### 安装要求

- Python 3.x
- 支持 curses 模块的终端

### 运行示例

```bash
# 克隆或下载项目
git clone <repository-url>
cd selection

# 运行示例程序
python example_single_node.py
```

示例程序包含3个演示：
1. **基本工作流程** - 简单的层级菜单导航
2. **动态菜单生成** - 根据选择动态创建菜单
3. **支持返回的工作流程** - 复杂的项目管理界面

## 基本用法

```python
from dynamic_chain_framework import DynamicFramework, Node, Choice

# 创建框架实例
framework = DynamicFramework()

# 创建初始节点
start_node = framework.create_node("主菜单")

# 定义回调函数
def work_callback(node: Node, choice: Choice):
    print(f"选择了: {choice.name}")

    # 创建子菜单
    work_node = framework.create_node("工作选择")

    def task_callback(node: Node, choice: Choice):
        print(f"执行任务: {choice.name}")
        # 任务完成后流程结束

    work_node.add_choice("编程任务", task_callback)
    work_node.add_choice("设计任务", task_callback)

    # 推入新节点并继续
    framework.push_node(work_node)
    framework.next()

# 添加选项到主菜单
start_node.add_choice("开始工作", work_callback)
start_node.add_choice("退出程序", lambda n, c: None)

# 启动框架
framework.start(start_node)
```

## 核心概念

### 节点 (Node)
节点代表一个菜单界面，包含标题和多个选择项。

### 选择项 (Choice)
选择项包含显示名称和关联的回调函数，当用户选择时执行。

### 框架 (DynamicFramework)
框架负责：
- 管理节点栈（支持返回功能）
- 显示用户界面
- 处理用户输入
- 维护选择历史

## 高级功能

### 动态菜单生成

```python
def category_callback(node: Node, choice: Choice):
    category = choice.name
    dynamic_node = framework.create_node(f"{category}相关")

    if "技术" in category:
        dynamic_node.add_choice("Python", tech_callback)
        dynamic_node.add_choice("JavaScript", tech_callback)
    elif "设计" in category:
        dynamic_node.add_choice("UI设计", design_callback)
        dynamic_node.add_choice("平面设计", design_callback)

    framework.push_node(dynamic_node)
    framework.next()
```

### 获取选择历史

```python
# 获取完整历史
history = framework.get_context('selection_history')

# 获取用户选择路径
for item in history:
    print(f"{item['node_title']} -> {item['choice_name']}")
```

## 键盘操作

| 按键 | 功能 |
|------|------|
| ↑↓   | 导航选项 |
| Enter | 确认选择 |
| q     | 退出程序 |
| b     | 返回上一级 |

## 项目结构

```
selection/
├── dynamic_chain_framework.py    # 核心框架代码
├── example_single_node.py        # 使用示例
├── README.md                     # 项目文档
├── CLAUDE.md                     # Claude Code 指导
└── .gitignore                    # Git 忽略规则
```

## API 参考

### DynamicFramework 类

```python
class DynamicFramework:
    def __init__(self)
    def create_node(self, title: str) -> Node
    def push_node(self, node: Node)
    def pop_node(self) -> Optional[Node]
    def add_choice(self, name: str, callback: Callable) -> Choice
    def start(self, initial_node: Node)
    def get_context(self, key: str = None) -> Any
    def clear_context(self)
```

### Node 类

```python
class Node:
    def __init__(self, title: str = "")
    def add_choice(self, name: str, callback: Callable) -> Choice
    def clear_choices(self)
    def get_choices(self) -> List[Choice]
```

### Choice 类

```python
class Choice:
    def __init__(self, name: str, callback: Callable)
```

## 许可证

本项目采用 MIT 许可证。

## 贡献

欢迎提交 Issue 和 Pull Request！

## 更新日志

### v1.0.0
- 初始版本
- 基于单节点架构的动态选择框架
- 支持curses彩色界面
- 完整的示例和文档