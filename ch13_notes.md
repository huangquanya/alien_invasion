# 第13章 外星人 - 笔记

> **项目：** 《外星人入侵》游戏 - 添加外星人
> **技术栈：** Python + Pygame（承接第12章）
> **源码：** `alien_invasion/` 目录（git 管理）

---

## git 提交记录

| Commit | 章节 | 内容 |
|--------|------|------|
| a7d9432 | 13.2 | 创建第一个外星人 - Alien类、blitme、实例化 |
| 1821488 | 13.3 | 创建一群外星人 - create_fleet、网格布局 |
| 1821488 | 13.4 | 外星人群移动 - alien.update()、check_edges()、触边下移+反向 |
| e554d45 | 13.5 | 射杀外星人 - groupcollide碰撞检测、全灭重建舰队 |
| 5c61540 | 13.6 | 结束游戏 - GameStats、spritecollideany、game_active、Q键退出 |

---

## 项目文件结构

```
alien_invasion/
├── alien_invasion.py   # 主入口，游戏循环（含 game_active 标志）
├── settings.py          # 所有设置（飞船/子弹/外星人参数）
├── ship.py              # 飞船类（center_ship 重置方法）
├── bullet.py            # 子弹类（继承 Sprite）
├── alien.py             # 外星人（Sprite，位置、移动、边缘检测）
├── game_functions.py    # 事件处理、碰撞检测、舰队管理
├── game_stats.py        # 统计信息（ships_left）
├── ch12_notes.md        # 第12章笔记
├── ch13_raw.txt         # 原始章节内容
└── images/
    ├── ship.bmp
    └── alien.bmp        # 外星人图片（绿色小生物）
```

---

## 核心概念

### 1. 外星人网格（create_fleet）

```python
def get_number_aliens_x(ai_settings, alien_width):
    available_space_x = ai_settings.screen_width - 2 * alien_width
    return int(available_space_x / (2 * alien_width))

def get_number_rows(ai_settings, ship_height, alien_height):
    available_space_y = ai_settings.screen_height - 3*alien_height - ship_height
    return int(available_space_y / (2 * alien_height))
```

每个外星人占 2 个宽度的位置（自身宽度 + 间距），居中放置。

### 2. 舰队移动

```python
# alien.py
def update(self):
    self.x += self.ai_settings.alien_speed_factor * self.ai_settings.fleet_direction
    self.rect.x = self.x

def check_edges(self):
    return self.rect.right >= screen_rect.right or self.rect.left <= 0

# game_functions.py
def update_aliens(ai_settings, aliens):
    for alien in aliens.sprites():
        alien.update()
    for alien in aliens.sprites():
        if alien.check_edges():
            for a in aliens:
                a.rect.y += ai_settings.fleet_drop_speed
            ai_settings.fleet_direction *= -1
            break
```

触边后整个舰队下移一行（`a.rect.y += ...`），然后反向。

### 3. 碰撞检测

```python
# 子弹 vs 外星人
collisions = pygame.sprite.groupcollide(bullets, aliens, True, True)
# 第三个 True = 删除子弹，第四个 True = 删除外星人

# 外星人 vs 飞船
if pygame.sprite.spritecollideany(ship, aliens):
    # 碰撞发生了
```

### 4. GameStats

```python
class GameStats:
    def __init__(self, ai_settings):
        self.ships_left = ai_settings.ships_limit  # 默认3艘
```

### 5. 游戏结束流程

```
ship_hit() 被调用
  → ships_left -= 1
  → if ships_left > 0: 重置场景，返回 True
  → else: 游戏结束，返回 False

alien_invasion.py 主循环：
  hit = check_alien_ship_collisions(...)
  if not hit: game_active = False  # 游戏结束
```

---

## 外星人设置参数

| 参数 | 值 | 说明 |
|------|-----|------|
| alien_speed_factor | 1 | 水平移动速度 |
| fleet_drop_speed | 10 | 触边下移高度 |
| fleet_direction | 1 | 1=右，-1=左 |
| ships_limit | 3 | 剩余飞船数 |

---

## 章节知识点回顾

1. **Sprite 类**：Alien 和 Bullet 都继承 Sprite，可加入 Group
2. **编组碰撞**：`pygame.sprite.groupcollide(group1, group2, d1, d2)`
3. **单对象碰撞**：`pygame.sprite.spritecollideany(sprite, group)`
4. **舰队整体移动**：先逐个更新，再检查整体边缘，统一下移+反向
5. **game_active 模式**：仅在游戏进行时更新画面，非活动时冻结
6. **GameStats**：集中管理游戏中变化的统计信息

---

## 下章预告（第14章：记分）

- 记分板（Scoreboard）：显示当前分数
- 按钮系统：Play 按钮开始游戏
- 难度递进：随着等级提升，外星人移动更快
- 最高分：持久化保存最高分
