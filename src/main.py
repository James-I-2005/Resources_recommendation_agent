#!/usr/bin/env python3
"""
Charity Helper AI Agent - 主入口文件
"""

from src.agent.tools import create_charity_agent

def main():
    """主函数：演示Agent功能"""
    print("🤖 Charity Helper AI Agent")
    print("=" * 50)

    # 创建Agent
    agent = create_charity_agent()

    # 示例求助请求
    test_request = "我是一名贫困大学生，无法支付下学期的学费，希望能得到帮助。"

    print(f"求助信息：{test_request}")
    print("\n正在处理中...")

    try:
        # 处理请求
        result = agent.invoke({"input": test_request})
        print(f"\n处理结果：{result}")
    except Exception as e:
        print(f"处理失败：{str(e)}")
        print("请检查API配置和网络连接")

if __name__ == "__main__":
    main()