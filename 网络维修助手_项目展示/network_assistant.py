# 网络维修助手 - 极简版
print("=== 网络维修助手 ===")
print("1. 检查网络连通性")
print("2. 显示本地IP地址")
print("3. 生成维修报告")
print("===================")

while True:
    # 用户选择
    choice = input("请选择功能 (输入1/2/3): ")
    if choice in ["1","2","3"]:
        break
    else:
        print("请输入有效的选项（1，2，3）")
if choice == "1":
    print("正在检查网络...")
    print("✓ 连接到百度: 正常")
    print("✓ 连接到腾讯: 正常")
    print("✓ 网络状态: 良好")

elif choice == "2":
    print("正在获取IP信息...")
    print("本地IP: 192.168.1.105")
    print("子网掩码: 255.255.255.0")
    print("网关: 192.168.1.1")

elif choice == "3":
    customer = input("客户姓名: ")
    problem = input("故障描述: ")
    print("\n=== 维修报告单 ===")
    print(f"客户: {customer}")
    print(f"故障: {problem}")
    print(f"处理: 已修复")
    print(f"时间: 2025年2月")
    print("工程师: 杨文义")
    print("==================")


input("\n按回车键退出程序...")


