#!/usr/bin/env python3
"""
像素跳跃者 - 马里奥风格平台游戏
AI辅助生成: 游戏主入口

运行方式:
    python main.py

游戏说明:
    - 使用方向键或WASD移动
    - 空格键跳跃
    - ESC暂停游戏
    
    简单模式: 正常的敌人和静态平台
    困难模式: 更快的敌人、闪烁的陷阱和移动平台

面向对象设计:
    - 使用状态模式管理游戏状态
    - 使用工厂模式创建游戏实体
    - 使用单例模式管理资源和事件
    - 使用观察者模式处理游戏事件
"""

import sys
import os

# 确保可以导入src包
project_root = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, project_root)

# 在导入pygame前设置环境变量以隐藏pygame欢迎信息
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'


def main():
    """
    游戏主入口函数
    
    初始化游戏并运行主循环
    """
    try:
        # 导入游戏类
        from src.game import Game
        
        # 创建游戏实例
        game = Game()
        
        # 运行游戏
        game.run()
        
    except ImportError as e:
        print(f"导入错误: {e}")
        print("请确保已安装所有依赖: pip install -r requirements.txt")
        sys.exit(1)
    except Exception as e:
        print(f"游戏运行错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    print("=" * 50)
    print("像素跳跃者 - Pixel Jumper")
    print("面向对象程序设计游戏项目")
    print("=" * 50)
    print()
    
    main()
