#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
单节点动态框架使用示例
演示如何使用简洁的单节点架构和动态回调控制
"""

from dynamic_chain_framework import DynamicFramework, Node, Choice


def example_1_basic_workflow():
    """示例1：基本工作流程"""
    print("=== 示例1：基本工作流程 ===")

    framework = DynamicFramework()

    # 创建初始node
    start_node = framework.create_node("主菜单")

    def work_callback(node: Node, choice: Choice):
        """工作选择回调"""
        print(f"选择了: {choice.name}")

        # 创建新的工作node
        work_node = framework.create_node("工作选择")

        # 向工作node添加选择
        def programming_callback(node: Node, choice: Choice):
            print(f"选择了编程工作: {choice.name}")

            # 创建编程node
            programming_node = framework.create_node("编程任务")

            def python_callback(node: Node, choice: Choice):
                print(f"选择了: {choice.name}")
                # 结束流程 - 不创建新node，不调用next
                pass

            programming_node.add_choice("Python开发", python_callback)
            programming_node.add_choice("JavaScript开发", python_callback)

            # 推入新的编程node并继续
            framework.push_node(programming_node)
            framework.next()

        def design_callback(node: Node, choice: Choice):
            print(f"选择了设计工作: {choice.name}")

            # 创建设计node
            design_node = framework.create_node("设计任务")

            def ui_callback(node: Node, choice: Choice):
                print(f"选择了: {choice.name}")
                # 结束流程
                pass

            design_node.add_choice("UI设计", ui_callback)
            design_node.add_choice("UX设计", ui_callback)

            # 推入新的设计node并继续
            framework.push_node(design_node)
            framework.next()

        work_node.add_choice("编程任务", programming_callback)
        work_node.add_choice("设计任务", design_callback)

        # 推入工作node并继续
        framework.push_node(work_node)
        framework.next()

    def study_callback(node: Node, choice: Choice):
        """学习选择回调"""
        print(f"选择了: {choice.name}")

        # 创建学习node
        study_node = framework.create_node("学习选择")

        def course_callback(node: Node, choice: Choice):
            print(f"选择了课程: {choice.name}")
            # 结束流程
            pass

        study_node.add_choice("编程课程", course_callback)
        study_node.add_choice("设计课程", course_callback)
        study_node.add_choice("管理课程", course_callback)

        # 推入学习node并继续
        framework.push_node(study_node)
        framework.next()

    def exit_callback(node: Node, choice: Choice):
        """退出回调 - 结束程序"""
        print("选择退出程序")
        # 不调用任何方法，程序将结束

    # 向初始node添加选择
    start_node.add_choice("开始工作", work_callback)
    start_node.add_choice("开始学习", study_callback)
    start_node.add_choice("退出程序", exit_callback)

    # 启动流程
    framework.start(start_node)

    print("流程结束")
    print("选择历史:", framework.get_context('selection_history'))


def example_2_dynamic_menu():
    """示例2：动态菜单生成"""
    print("\n=== 示例2：动态菜单生成 ===")

    framework = DynamicFramework()

    # 创建分类node
    category_node = framework.create_node("选择类别")

    def category_callback(node: Node, choice: Choice):
        """类别选择回调 - 根据选择动态生成菜单"""
        category = choice.name

        # 创建动态选项node
        dynamic_node = framework.create_node(f"{category}相关")

        if "技术" in category:
            def tech_callback(node: Node, choice: Choice):
                print(f"选择了技术: {choice.name}")
                # 结束流程
                pass

            dynamic_node.add_choice("Python", tech_callback)
            dynamic_node.add_choice("Java", tech_callback)
            dynamic_node.add_choice("JavaScript", tech_callback)
            dynamic_node.add_choice("Go", tech_callback)

        elif "设计" in category:
            def design_callback(node: Node, choice: Choice):
                print(f"选择了设计: {choice.name}")
                # 结束流程
                pass

            dynamic_node.add_choice("UI设计", design_callback)
            dynamic_node.add_choice("平面设计", design_callback)
            dynamic_node.add_choice("网页设计", design_callback)
            dynamic_node.add_choice("动画设计", design_callback)

        elif "管理" in category:
            def manage_callback(node: Node, choice: Choice):
                print(f"选择了管理: {choice.name}")
                # 结束流程
                pass

            dynamic_node.add_choice("项目管理", manage_callback)
            dynamic_node.add_choice("团队管理", manage_callback)
            dynamic_node.add_choice("时间管理", manage_callback)
            dynamic_node.add_choice("财务管理", manage_callback)

        # 推入动态生成的node并继续
        framework.push_node(dynamic_node)
        framework.next()

    # 添加类别选择
    category_node.add_choice("技术类", category_callback)
    category_node.add_choice("设计类", category_callback)
    category_node.add_choice("管理类", category_callback)

    # 启动流程
    framework.start(category_node)

    print("动态菜单流程结束")
    print("选择历史:", framework.get_context('selection_history'))


def example_3_workflow_with_back():
    """示例3：支持返回的工作流程"""
    print("\n=== 示例3：支持返回的工作流程 ===")

    framework = DynamicFramework()

    # 创建主菜单node
    main_node = framework.create_node("主菜单")

    def project_callback(node: Node, choice: Choice):
        """项目管理回调"""
        print(f"进入: {choice.name}")

        # 创建项目管理node
        project_node = framework.create_node("项目管理")

        def create_project_callback(node: Node, choice: Choice):
            """创建项目回调"""
            print(f"执行: {choice.name}")

            # 创建项目详情node
            detail_node = framework.create_node("项目详情")

            def detail_callback(node: Node, choice: Choice):
                print(f"项目操作: {choice.name}")
                # 可以选择返回或结束
                pass

            detail_node.add_choice("设置基本信息", detail_callback)
            detail_node.add_choice("配置团队成员", detail_callback)
            detail_node.add_choice("设置时间计划", detail_callback)
            detail_node.add_choice("完成创建", detail_callback)

            # 推入详情node
            framework.push_node(detail_node)
            framework.next()

        def list_project_callback(node: Node, choice: Choice):
            """列出项目回调"""
            print(f"执行: {choice.name}")

            # 创建项目列表node
            list_node = framework.create_node("项目列表")

            def project_detail_callback(node: Node, choice: Choice):
                print(f"查看项目: {choice.name}")
                # 返回主菜单或继续查看详情
                pass

            # 模拟项目列表
            list_node.add_choice("项目A - Web开发", project_detail_callback)
            list_node.add_choice("项目B - 移动应用", project_detail_callback)
            list_node.add_choice("项目C - 数据分析", project_detail_callback)
            list_node.add_choice("返回主菜单", lambda n, c: None)  # 不创建新node，会自动返回

            # 推入列表node
            framework.push_node(list_node)
            framework.next()

        project_node.add_choice("创建新项目", create_project_callback)
        project_node.add_choice("查看现有项目", list_project_callback)

        # 推入项目管理node
        framework.push_node(project_node)
        framework.next()

    def settings_callback(node: Node, choice: Choice):
        """设置回调"""
        print(f"进入: {choice.name}")

        # 创建设置node
        settings_node = framework.create_node("系统设置")

        def setting_callback(node: Node, choice: Choice):
            print(f"设置项: {choice.name}")
            # 设置完成后可以返回
            pass

        settings_node.add_choice("用户设置", setting_callback)
        settings_node.add_choice("系统配置", setting_callback)
        settings_node.add_choice("权限管理", setting_callback)

        # 推入设置node
        framework.push_node(settings_node)
        framework.next()

    # 添加主菜单选择
    main_node.add_choice("项目管理", project_callback)
    main_node.add_choice("系统设置", settings_callback)
    main_node.add_choice("退出程序", lambda n, c: None)  # 退出

    # 启动流程
    framework.start(main_node)

    print("工作流程结束")
    print("完整选择历史:", framework.get_context('selection_history'))


def main():
    """主函数 - 选择要运行的示例"""
    print("单节点动态框架使用示例")
    print("=" * 50)

    examples = [
        ("1", "基本工作流程", example_1_basic_workflow),
        ("2", "动态菜单生成", example_2_dynamic_menu),
        ("3", "支持返回的工作流程", example_3_workflow_with_back),
    ]

    print("\n可用示例:")
    for code, name, _ in examples:
        print(f"{code}. {name}")

    try:
        choice = input("\n请选择要运行的示例 (1-3): ").strip()

        for code, name, func in examples:
            if choice == code:
                print(f"\n开始运行: {name}")
                print("=" * 50)
                func()
                break
        else:
            print("无效选择，运行默认示例...")
            example_1_basic_workflow()

    except KeyboardInterrupt:
        print("\n\n程序被用户中断")
    except Exception as e:
        print(f"\n运行错误: {e}")


if __name__ == "__main__":
    main()