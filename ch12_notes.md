# 第12章 武装飞船 - 笔记

> **项目：《外星人入侵》游戏**
> **技术栈：** Python + Pygame
> **源码：** `alien_invasion/` 目录（git 管理）

---

## 本章成果

完成第12章的全部代码，每步对应一个 git commit，可在 `git log` 中查看完整演进历史。

### git 提交记录

| Commit | 章节 | 内容 |
|--------|------|------|
| abb6068 | 12.1-12.4 | 初始化项目骨架（settings/ship/alien_invasion） |
| df34c30 | 12.5 | 创建 game_functions 模块（check_events + update_screen） |
| ccb21f0 | 12.6 | 驾驶飞船：左右移动、速度因子、边界限制 |
| f940935 | 12.6.6 | 重构 check_events → check_keydown_events / check_keyup_events |
| 0ec0048 | 12.8 | 射击功能：Bullet类、子弹编组、空格发射、限弹3发 |
| f36bdc9 | 12.8.8 | 抽取 fire_bullet() 函数 |

---

## 项目文件结构

```
alien_invasion/
├── alien_invasion.py   # 主入口，游戏循环
├── settings.py         # 所有游戏设置（屏幕、飞船、子弹）
├── ship.py             # 飞船类（位置、移动、绘制）
├── bullet.py           # 子弹类（Sprite子类，向上飞行）
├── game_functions.py   # 游戏函数模块（事件、屏幕更新、射击）
└── images/
    └── ship.bmp        # 飞船图片（绿色三角形）
```

---

## 核心概念

### 1. Pygame 初始化与游戏循环

```python
pygame.init()
screen = pygame.display.set_mode((1200, 700))
while True:
    # 事件处理
    # 状态更新
    # 屏幕绘制
    pygame.display.flip()  # 让最近绘制的屏幕可见
```

### 2. 事件驱动（game_functions.py）

```python
for event in pygame.event.get():
    if event.type == pygame.QUIT:
        sys.exit()
    elif event.type == pygame.KEYDOWN:
        # 按键按下
    elif event.type == pygame.KEYUP:
        # 按键松开
```

**重构后结构：**
- `check_events()` → 分发事件
- `check_keydown_events()` → 处理按键按下
- `check_keyup_events()` → 处理按键松开

### 3. 飞船移动（标志位模式）

```python
# ship.py
self.moving_right = False
self.moving_left = False

def update(self):
    if self.moving_right and self.rect.right < self.screen_rect.right:
        self.center += self.ai_settings.ship_speed_factor
    if self.moving_left and self.rect.left > 0:
        self.center -= self.ai_settings.ship_speed_factor
    self.rect.centerx = self.center
```

**为什么用标志位而不是直接修改坐标？**
- 事件循环每次只执行一次，但游戏循环每秒执行60次
- 按住右键时，每帧移动 1.5 像素，实现"持续移动"

### 4. 小数位置存储（精确控制）

```python
self.center = float(self.rect.centerx)  # 存储小数
self.rect.centerx = self.center         # 赋值时只取整数部分
```

rect 的 centerx 只接受整数，小数部分会丢失。用单独的 float 变量存储，移动时用小数计算，只在最后赋值给 rect。

### 5. 子弹系统（Sprite + Group）

```python
# bullet.py 继承 Sprite
class Bullet(Sprite):
    def __init__(self, ai_settings, screen, ship):
        super().__init__()
        self.rect = pygame.Rect(0, 0, width, height)
        self.rect.centerx = ship.rect.centerx
        self.rect.top = ship.rect.top
        self.y = float(self.rect.y)

    def update(self):
        self.y -= self.speed_factor  # 向上移动
        self.rect.y = self.y

# 主循环中管理编组
bullets = Group()
bullets.update()      # 自动调用每个 Bullet.update()
bullets.remove(bullet) # 删除已消失的子弹
```

**为什么继承 Sprite？**
- Sprite 是 pygame 提供的高级对象，可加入 Group 编组
- 对 Group 调用 `update()` 会自动对每个精灵调用其 `update()` 方法

### 6. 重构原则

本章展示了典型的重构节奏：
- 初始：所有代码堆在 `alien_invasion.py` 主循环中
- 中期：将相关代码抽取为独立函数（`game_functions` 模块）
- 后期：函数太复杂时，再拆成更小的子函数

---

## 子弹设置参数（settings.py）

| 参数 | 值 | 说明 |
|------|-----|------|
| bullet_speed_factor | 1 | 子弹速度（像素/帧） |
| bullet_width | 3 | 子弹宽度（像素） |
| bullet_height | 15 | 子弹高度（像素） |
| bullet_color | (60,60,60) | 深灰色 |
| bullets_allowed | 3 | 屏幕上最多3颗子弹 |

---

## 章节回顾（第12章知识点）

1. **Pygame 基础**：初始化、display、event loop、flip
2. **面向对象重构**：将功能分离到独立模块
3. **持续移动**：标志位 + 每帧更新
4. **小数精度**：float 存储位置，只在最后赋值给 rect
5. **Sprite 和 Group**：pygame.sprite 的核心用法
6. **重构**：代码变复杂时及时拆分

---

## 下章预告（第13章：外星人）

- 创建外星人并添加到屏幕
- 检测子弹与外星人的碰撞（`pygame.sprite.groupcollide`）
- 生成一群外星人
- 外星人群左右移动，触边下落
- 玩家飞船被碰撞后游戏结束
