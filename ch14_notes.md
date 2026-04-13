# 第14章 记分 — 完结《外星人入侵》

## 本章主题

为游戏添加 Play 按钮（开始/重置）、记分系统（得分/最高分/等级/飞船图标）、等级制度（随等级提升速度加快）。

---

## 14.1 添加 Play 按钮

### 核心改动

**game_stats.py**: 新增 `game_active = False`，游戏启动时处于非活动状态，等待玩家点击 Play 按钮。

**button.py**（新文件）: Button 类
- `prep_msg()`: 将文本渲染为图像（pygame.font）
- `draw_button()`: 先 `screen.fill()` 填充矩形，再 `screen.blit()` 文本图像
- 使用默认字体 `pygame.font.SysFont(None, 48)`

**alien_invasion.py**:
- 创建 `play_button = Button(ai_settings, screen, "Play")`
- 替换本地 `game_active` → `stats.game_active`

**game_functions.py**:
- `check_events()`: 增加 `stats`、`play_button` 参数；处理 `pygame.MOUSEBUTTONDOWN` 事件
- `check_play_button()`: 检测鼠标单击位置是否在按钮 rect 内（`collidepoint`）
  - 仅在 `button_clicked and not stats.game_active` 时才启动游戏
  - 重置统计、重置飞船位置、清空子弹/外星人、隐藏光标
- `update_screen()`: `if not stats.game_active: play_button.draw_button()`
- `ship_hit()`: 游戏结束时 `pygame.mouse.set_visible(True)` 恢复光标

### 交互逻辑

1. 游戏启动 → 显示 Play 按钮，光标可见
2. 鼠标单击 Play 按钮 → `stats.game_active = True`，光标隐藏，游戏开始
3. 游戏结束（飞船用尽）→ `game_active = False`，光标恢复，Play 按钮重新显示
4. 再次单击 Play 按钮 → 重置所有状态，新游戏开始

---

## 14.2 提高等级

### Settings 重构

将设置拆分为**静态**（不变）和**动态**（随游戏变化）两类：

```python
def __init__(self):
    # 静态设置（始终不变）
    self.screen_width = 1200
    self.ships_limit = 3
    self.speedup_scale = 1.1      # 速度倍率（每级×1.1）
    self.score_scale = 1.5        # 点数倍率（每级×1.5）
    self.initialize_dynamic_settings()

def initialize_dynamic_settings(self):
    # 动态设置（游戏开始时重置）
    self.ship_speed_factor = 1.5
    self.bullet_speed_factor = 1.5
    self.alien_speed_factor = 1
    self.fleet_direction = 1
    self.alien_points = 50

def increase_speed(self):
    self.ship_speed_factor *= self.speedup_scale
    self.bullet_speed_factor *= self.speedup_scale
    self.alien_speed_factor *= self.speedup_scale
    self.alien_points = int(self.alien_points * self.score_scale)
```

### 触发时机

- **开始新游戏**（`check_play_button`）: 调用 `initialize_dynamic_settings()` 重置速度
- **消灭整群外星人**（`check_bullet_alien_collisions`）: 调用 `increase_speed()` 提高速度

---

## 14.3 记分系统

### 新增统计信息（game_stats.py）

```python
def __init__(self, ai_settings):
    self.high_score = 0    # 最高分，在任何情况下都不重置

def reset_stats(self):
    self.ships_left = self.ai_settings.ships_limit
    self.score = 0
    self.level = 1
```

### Scoreboard 类（scoreboard.py）

```python
# 显示4类信息：当前得分、最高得分、等级、剩余飞船（图形）
self.prep_score()      # 圆整到10的整数倍 + 千分位分隔符
self.prep_high_score() # 屏幕顶部中央
self.prep_level()      # 得分下方
self.prep_ships()      # 屏幕左上角，用 Ship Sprite 编组绘制
```

**prep_score() 圆整逻辑**:
```python
rounded_score = int(round(self.stats.score, -1))  # -1 表示圆整到10的整数倍
score_str = "{:,}".format(rounded_score)           # 1,000,000
```

### 计分流程

`check_bullet_alien_collisions`:
1. `pygame.sprite.groupcollide(bullets, aliens, True, True)` 返回碰撞字典
2. 遍历字典值（每个值是被同一子弹击中的外星人列表），累加得分
3. 每次得分变化后调用 `check_high_score()` 检查是否刷新最高分
4. 若 `len(aliens) == 0`（全灭）:
   - `bullets.empty()`
   - `ai_settings.increase_speed()`
   - `stats.level += 1`
   - `sb.prep_level()`
   - `create_fleet()` 重建外星人群

### 飞船图形（prep_ships）

```python
self.ships = Group()
for ship_number in range(self.stats.ships_left):
    ship = Ship(self.ai_settings, self.screen)
    ship.rect.x = 10 + ship_number * ship.rect.width
    ship.rect.y = 10
    self.ships.add(ship)
```

→ 屏幕左上角横排显示3艘飞船图形（经典的街机风格）

### 满分加分细节（不遗漏）

宽子弹可能同时击中多个外星人：
```python
for alien_list in collisions.values():  # 遍历每颗子弹的击中列表
    stats.score += ai_settings.alien_points * len(alien_list)
```

---

## 文件结构（14章完成后）

```
alien_invasion/
├── alien_invasion.py   # 主循环：创建Scoreboard + Play按钮
├── settings.py         # 静态/动态分离，speedup_scale, score_scale
├── ship.py             # 继承 Sprite（供Scoreboard绘制飞船图标）
├── alien.py            # 外星人
├── bullet.py           # 子弹
├── button.py           # Play按钮（新增）
├── scoreboard.py       # 记分牌（新增）
├── game_stats.py       # score/high_score/level/game_active
├── game_functions.py  # 记分逻辑、等级递增、Play按钮检测
└── images/
    └── ship.bmp
```

---

## 下章预告（第15章 数据可视化）

告别 Pygame，进入 **matplotlib 数据可视化** 项目。
- 绘制折线图、散点图
- 随机游走模拟
- CSV 数据绑定
