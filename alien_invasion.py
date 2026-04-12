"""《外星人入侵》游戏主文件 - 12.6: 添加飞船驾驶"""

import pygame

from settings import Settings
from ship import Ship
import game_functions as gf


def run_game():
    """初始化游戏并创建屏幕对象"""
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height)
    )
    pygame.display.set_caption("Alien Invasion")

    # 创建飞船
    ship = Ship(ai_settings, screen)

    # 开始游戏主循环
    while True:
        gf.check_events(ship)
        ship.update()
        gf.update_screen(ai_settings, screen, ship)


if __name__ == '__main__':
    run_game()
