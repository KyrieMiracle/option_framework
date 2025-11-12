#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
动态链式选择流程框架 - 单节点架构版本
一个完全基于单节点管理和动态选项的命令行选择框架
"""

import curses
from typing import List, Callable, Any, Dict, Optional


class Choice:
    """选择项类 - 管理选择名称和回调函数"""

    def __init__(self, name: str, callback: Callable):
        self.name = name                    # 选择名称
        self.callback = callback            # 回调函数


class Node:
    """节点类 - 管理所有选择项"""

    def __init__(self, title: str = ""):
        self.title = title                  # 节点标题
        self.choices: List[Choice] = []     # 管理所有choice

    def add_choice(self, name: str, callback: Callable):
        """添加choice到当前node"""
        choice = Choice(name, callback)
        self.choices.append(choice)
        return choice

    def clear_choices(self):
        """清空所有choice"""
        self.choices.clear()

    def get_choices(self) -> List[Choice]:
        """获取所有choice"""
        return self.choices.copy()


class DynamicFramework:
    """动态选择框架主类 - 单节点架构"""

    def __init__(self):
        self.node_stack: List[Node] = []    # node历史栈
        self.current_node: Optional[Node] = None  # 当前活跃node
        self.context: Dict[str, Any] = {}   # 上下文数据
        self.stdscr = None
        self.current_choice = 0
        self.is_running = False

    def create_node(self, title: str = "") -> Node:
        """
        创建新node

        Args:
            title: node标题

        Returns:
            Node: 创建的node对象
        """
        return Node(title)

    def push_node(self, node: Node):
        """
        将新node设为当前node，旧node入栈

        Args:
            node: 要设为当前的node
        """
        if self.current_node is not None:
            self.node_stack.append(self.current_node)
        self.current_node = node
        self.current_choice = 0

    def pop_node(self) -> Optional[Node]:
        """
        返回上一个node

        Returns:
            Optional[Node]: 返回的node，如果没有则返回None
        """
        if self.node_stack:
            self.current_node = self.node_stack.pop()
            self.current_choice = 0
            return self.current_node
        return None

    def add_choice(self, name: str, callback: Callable):
        """
        向当前node添加choice

        Args:
            name: 选择名称
            callback: 回调函数

        Returns:
            Choice: 创建的choice对象
        """
        if self.current_node is None:
            raise ValueError("请先创建或设置当前node")

        return self.current_node.add_choice(name, callback)

    def next(self):
        """继续执行流程 - 显示当前node的选择"""
        if not self.is_running:
            return

        if self.current_node is None:
            self._show_final_results()
            self.is_running = False
            return

        if not self.current_node.get_choices():
            self._show_message("当前节点没有可用选项")
            # 尝试返回上一个node
            if not self.pop_node():
                self._show_final_results()
                self.is_running = False
                return
            self.next()
            return

        # 显示选择菜单
        selected_choice = self._show_menu()

        if selected_choice == -1:
            # 用户选择返回，已经pop_node，继续显示当前node
            self.next()
            return
        elif selected_choice is not None:
            choice = self.current_node.choices[selected_choice]

            # 记录选择历史
            if 'selection_history' not in self.context:
                self.context['selection_history'] = []
            self.context['selection_history'].append({
                'node_title': self.current_node.title,
                'choice_name': choice.name
            })

            # 执行选择回调
            try:
                choice.callback(self.current_node, choice)
                # 回调完成后继续流程
                self.next()
            except Exception as e:
                self._show_error(f"回调执行错误: {e}")
                # 错误时继续当前流程
                self.next()
        else:
            # 用户退出
            self.is_running = False

    def start(self, initial_node: Node):
        """
        启动流程

        Args:
            initial_node: 初始node
        """
        self.current_node = initial_node
        self.is_running = True
        self.context.clear()
        self.node_stack.clear()

        try:
            curses.wrapper(self._curses_main)
        except KeyboardInterrupt:
            print("\n程序被用户中断")
            self._cleanup()
        except Exception as e:
            print(f"运行错误: {e}")
            self._cleanup()

    def _curses_main(self, stdscr):
        """curses主循环"""
        self.stdscr = stdscr
        curses.curs_set(0)
        
        # Enable keypad mode for special keys (important for Windows)
        stdscr.keypad(True)
        # Ensure blocking input mode
        stdscr.nodelay(False)
        # Set timeout to avoid input lag
        stdscr.timeout(-1)

        # 检查终端是否支持颜色
        if curses.has_colors():
            curses.start_color()
            curses.use_default_colors()
            # 初始化颜色对
            curses.init_pair(1, curses.COLOR_BLACK, curses.COLOR_WHITE)   # 高亮
            curses.init_pair(2, curses.COLOR_WHITE, curses.COLOR_BLUE)     # 标题
            curses.init_pair(3, curses.COLOR_CYAN, curses.COLOR_BLACK)     # 描述
            curses.init_pair(4, curses.COLOR_GREEN, curses.COLOR_BLACK)    # 栈信息

        # 开始执行流程
        self.next()

    def _show_menu(self) -> Optional[int]:
        """显示选择菜单"""
        choices = self.current_node.get_choices()
        if not choices:
            return None

        self.current_choice = 0

        while True:
            self.stdscr.clear()

            # 显示标题
            title = self.current_node.title or "选择菜单"
            title_text = f"=== {title} ==="
            self.stdscr.addstr(0, 0, title_text, curses.color_pair(2) | curses.A_BOLD)

            # 显示栈信息
            if self.node_stack:
                stack_text = f"栈深度: {len(self.node_stack)} (可用 'b' 返回)"
                self.stdscr.addstr(1, 0, stack_text, curses.color_pair(4))

            # 显示选项
            for i, choice in enumerate(choices):
                prefix = "→ " if i == self.current_choice else "  "
                choice_text = f"{prefix}{choice.name}"

                if i == self.current_choice:
                    self.stdscr.addstr(i + 3, 0, choice_text, curses.color_pair(1) | curses.A_BOLD)
                else:
                    self.stdscr.addstr(i + 3, 0, choice_text)

            # 显示操作提示
            help_y = len(choices) + 4
            help_text = "使用 ↑↓/k/j 选择，Enter 确认，q 退出"
            if self.node_stack:
                help_text += "，b 返回"
            self.stdscr.addstr(help_y, 0, help_text)

            # 显示上下文信息（简化版）
            if self.context.get('selection_history'):
                history_text = f"选择历史: {len(self.context['selection_history'])} 项"
                self.stdscr.addstr(help_y + 1, 0, history_text, curses.color_pair(3))

            self.stdscr.refresh()

            # 处理键盘输入
            try:
                key = self.stdscr.getch()
            except:
                continue

            # Handle UP arrow (support multiple key codes for Windows compatibility)
            # Windows curses may return different codes
            if key == curses.KEY_UP or key == ord('k') or key == ord('K') or key == 450:
                self.current_choice = max(0, self.current_choice - 1)
                continue
            # Handle DOWN arrow (support multiple key codes for Windows compatibility)
            elif key == curses.KEY_DOWN or key == ord('j') or key == ord('J') or key == 456:
                self.current_choice = min(len(choices) - 1, self.current_choice + 1)
                continue
            # Handle ENTER
            elif key == ord('\n') or key == ord('\r') or key == curses.KEY_ENTER or key == 10 or key == 13:
                return self.current_choice
            # Handle quit
            elif key == ord('q') or key == ord('Q'):
                return None
            # Handle back
            elif key == ord('b') or key == ord('B'):
                # 返回上一个node
                if self.pop_node():
                    return -1  # 特殊返回值表示返回
                return None

    def _show_message(self, message: str):
        """显示消息"""
        if self.stdscr:
            self.stdscr.clear()
            self.stdscr.addstr(0, 0, message, curses.color_pair(2))
            self.stdscr.addstr(2, 0, "按任意键继续...")
            self.stdscr.refresh()
            self.stdscr.getch()

    def _show_error(self, error_message: str):
        """显示错误信息"""
        if self.stdscr:
            self.stdscr.clear()
            self.stdscr.addstr(0, 0, f"错误: {error_message}", curses.color_pair(1) | curses.A_BOLD)
            self.stdscr.addstr(2, 0, "按任意键继续...")
            self.stdscr.refresh()
            self.stdscr.getch()

    def _show_final_results(self):
        """显示最终结果"""
        if self.stdscr:
            self.stdscr.clear()
            self.stdscr.addstr(0, 0, "=== 流程完成 ===", curses.color_pair(2) | curses.A_BOLD)

            y = 2
            if self.context.get('selection_history'):
                self.stdscr.addstr(y, 0, "选择历史:")
                y += 1
                for i, item in enumerate(self.context['selection_history']):
                    history_text = f"{i+1}. {item['node_title']} -> {item['choice_name']}"
                    self.stdscr.addstr(y, 0, history_text, curses.color_pair(3))
                    y += 1

            self.stdscr.addstr(y + 1, 0, "按任意键退出...")
            self.stdscr.refresh()
            self.stdscr.getch()

    def get_context(self, key: str = None) -> Any:
        """获取上下文信息"""
        if key is None:
            return self.context.copy()
        return self.context.get(key)

    def clear_context(self):
        """清空上下文"""
        self.context.clear()

    def _cleanup(self):
        """清理资源"""
        self.is_running = False
        if self.stdscr:
            self.stdscr.clear()
            self.stdscr.refresh()