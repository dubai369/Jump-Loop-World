# 像素跳跃者 - Pixel Jumper

> 基于面向对象程序设计思想的马里奥风格平台游戏

## 项目概述

这是一款使用 Python + Pygame 开发的2D横版过关游戏，采用像素艺术风格。游戏包含两个难度模式：

- **简单模式**：经典平台跳跃玩法，正常速度的敌人和静态障碍物
- **困难模式**：更快的敌人、闪烁的尖刺陷阱和移动平台

## 运行要求

- Python 3.8+
- Pygame 2.5+
- Pillow 10.0+

## 安装与运行

```bash
# 1. 安装依赖
pip install -r requirements.txt

# 2. 生成精灵图（首次运行需要）
python generate_sprites.py

# 3. 运行游戏
python main.py
```

## 游戏操作

| 按键 | 功能 |
|------|------|
| ← → 或 A D | 左右移动 |
| ↑ 或 W 或 空格 | 跳跃 |
| ESC | 暂停/返回 |

## 项目结构

```
mario_game/
├── main.py                     # 游戏入口
├── generate_sprites.py         # 精灵生成脚本
├── requirements.txt            # 依赖列表
├── README.md                   # 本文件
├── docs/
│   └── design_document.md      # 设计文档
├── src/
│   ├── game.py                 # 游戏主类
│   ├── settings.py             # 配置常量
│   ├── core/                   # 核心模块
│   │   ├── state_machine.py    # 状态机
│   │   ├── resource_manager.py # 资源管理器
│   │   └── event_system.py     # 事件系统
│   ├── entities/               # 实体模块
│   │   ├── entity.py           # 实体基类
│   │   ├── player.py           # 玩家类
│   │   ├── enemies/            # 敌人类
│   │   └── items/              # 道具类
│   ├── levels/                 # 关卡模块
│   ├── graphics/               # 图形模块
│   ├── ui/                     # UI模块
│   ├── states/                 # 游戏状态
│   └── factories/              # 工厂类
└── assets/
    ├── sprites/                # 精灵图资源
    └── levels/                 # 关卡数据
```

## 设计模式应用

本项目应用了以下设计模式：

1. **单例模式** - Game、ResourceManager、EventSystem
2. **工厂模式** - EntityFactory、LevelFactory
3. **状态模式** - GameState及其子类
4. **观察者模式** - EventSystem事件订阅
5. **策略模式** - DifficultySettings难度配置

## AI辅助声明

本项目部分代码由AI辅助生成，所有AI生成的代码段均在文件头部和关键位置标注说明。AI生成的代码经过人工审核和修改以符合项目需求。

## 作者

游戏开发学习项目

## 许可证

仅供学习使用
