"""《外星人入侵》游戏主文件 - 14.1 Play按钮"""

import pygame
from pygame.sprite import Group

from settings import Settings
from ship import Ship
from alien import Alien
from game_stats import GameStats
from button import Button
import game_functions as gf


def run_game():
    """初始化游戏并创建屏幕对象"""
    pygame.init()
    ai_settings = Settings()
    screen = pygame.display.set_mode(
        (ai_settings.screen_width, ai_settings.screen_height)
    )
    pygame.display.set_caption("Alien Invasion")

    # 创建统计信息
    stats = GameStats(ai_settings)

    # 创建Play按钮
    play_button = Button(ai_settings, screen, "Play")

    # 创建飞船
    ship = Ship(ai_settings, screen)

    # 创建一个用于存储子弹的编组
    bullets = Group()

    # 创建一个外星人群
    aliens = Group()
    gf.create_fleet(ai_settings, screen, ship, aliens)

    # 开始游戏主循环
    while True:
        gf.check_events(ai_settings, screen, stats, play_button, ship,
                         aliens, bullets)

        if stats.game_active:
            ship.update()
            gf.update_bullets(bullets)
            gf.check_bullet_alien_collisions(ai_settings, screen, ship,
                                             aliens, bullets)
            hit = gf.check_alien_ship_collisions(
                ai_settings, screen, stats, ship, aliens, bullets)
            if not hit:
                stats.game_active = False
            else:
                gf.check_aliens_bottom(
                    ai_settings, screen, stats, ship, aliens, bullets)
            gf.update_aliens(ai_settings, aliens)

        gf.update_screen(ai_settings, screen, stats, ship, aliens,
                         bullets, play_button)


if __name__ == '__main__':
    run_game()
