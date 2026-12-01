import os
import random
import sys
import time
import pygame as pg


WIDTH, HEIGHT = 1100, 650
DELTA = {
    pg.K_UP: (0,-5),
    pg.K_DOWN:(0,+5),
    pg.K_LEFT:(-5,0),
    pg.K_RIGHT:(+5,0),
    }
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def check_bound(rct: pg.Rect) -> tuple[bool,bool]:
    """ 
    引数 : こうかとんRect or 爆弾Rect (Surfaceではない)
    戻り値 : タプル(横方向判定結果, 縦方向判定結果)
    画面外ならTrue, 画面外ならFalse
    """
    yoko, tate = True, True
    if rct.left < 0 or WIDTH < rct.right:  # 横方向のはみ出し判定
        yoko = False
    if rct.top < 0 or HEIGHT < rct.bottom:  # 縦方向のはみ出し
        tate = False
    return yoko, tate

def gameover(screen: pg.Surface) -> None:

    black = pg.Surface((WIDTH, HEIGHT))  # 黒い背景Surface
    pg.draw.rect(black, (0, 0, 0), (0, 0, WIDTH, HEIGHT))
    black.set_alpha(200)  # Surfaceの透明度を設定
    fonto = pg.font.Font(None, 80)  # 白文字でGame Over
    txt = fonto.render("Game Over", True, (255, 255, 255))
    txt_rct = txt.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    black.blit(txt, txt_rct)
    cc_img = pg.transform.rotozoom(pg.image.load("fig/8.png"), 0, 0.9)  # こうかとん画像
    cc_rct = cc_img.get_rect(center=(WIDTH // 2 - 200, HEIGHT // 2))
    cc_rcto = cc_img.get_rect(center=(WIDTH // 2 + 200, HEIGHT // 2))
    black.blit(cc_img, cc_rct)
    black.blit(cc_img, cc_rcto)

    screen.blit(black, [0, 0])
    pg.display.update()
    time.sleep(5)

    screen.blit(cc_img, [0, 0])
    
    pg.display.update()
    time.sleep(5)

# def init_bb_imgs() -> tuple[list[pg.Surface], list[int]]:
#     for r in range(1, 11):
#         bb_img = pg.Surface((20*r, 20*r))
#         pg.draw.circle(bb_img, (255, 0, 0), (10*r, 10*r), 10*r)
#         bb_imgs.append(bb_img)
#         bb_accs = [a for a in range(1, 11)]
#         avx = vx*bb_accs[min(tmr//500, 9)]
#         bb_img = bb_imgs[min(tmr//500, 9)]
#         bb_rct.width = bb_img.get_rect().width

import os
import random
import sys
import time
import pygame as pg


WIDTH, HEIGHT = 1100, 650
DELTA = {
    pg.K_UP: (0, -5),
    pg.K_DOWN: (0, +5),
    pg.K_LEFT: (-5, 0),
    pg.K_RIGHT: (+5, 0),
}
os.chdir(os.path.dirname(os.path.abspath(__file__)))


def check_bound(rct: pg.Rect) -> tuple[bool, bool]:
    """
    引数 : こうかとんRect or 爆弾Rect (Surfaceではない)
    戻り値 : タプル(横方向判定結果, 縦方向判定結果)
    画面内ならTrue, 画面外ならFalse
    """
    yoko, tate = True, True
    if rct.left < 0 or WIDTH < rct.right:  # 横方向のはみ出し判定
        yoko = False
    if rct.top < 0 or HEIGHT < rct.bottom:  # 縦方向のはみ出し
        tate = False
    return yoko, tate


def gameover(screen: pg.Surface) -> None:
    """
    ゲームオーバー時に半透明の黒い画面と「Game Over」、
    泣いているこうかとん画像を5秒間表示する関数
    引数 : スクリーンSurface
    """
    blackout = pg.Surface((WIDTH, HEIGHT))  # 黒い背景Surface
    pg.draw.rect(blackout, (0, 0, 0), (0, 0, WIDTH, HEIGHT))
    blackout.set_alpha(200)  # Surfaceの透明度を設定

    fonto = pg.font.Font(None, 80)  # 白文字でGame Over
    txt = fonto.render("Game Over", True, (255, 255, 255))
    txt_rct = txt.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    blackout.blit(txt, txt_rct)

    cc_img = pg.transform.rotozoom(pg.image.load("fig/8.png"), 0, 0.9)  # こうかとん画像
    cc_rct = cc_img.get_rect(center=(WIDTH // 2 - 200, HEIGHT // 2))
    cc_rcto = cc_img.get_rect(center=(WIDTH // 2 + 200, HEIGHT // 2))
    blackout.blit(cc_img, cc_rct)
    blackout.blit(cc_img, cc_rcto)

    screen.blit(blackout, [0, 0])
    pg.display.update()
    time.sleep(5)


def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200

    bb_img = pg.Surface((20, 20))  # 空のSurfaceの作成
    pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10)  # 赤い円
    bb_img.set_colorkey((0, 0, 0))  # 黒いのを透明に
    bb_rct = bb_img.get_rect()  # 爆弾Rectの取得
    bb_rct.centerx = random.randint(0, WIDTH)  # 爆弾の初期横座標
    bb_rct.centery = random.randint(0, HEIGHT)  # 爆弾の初期縦座標
    vx, vy = +5, +5  # 爆弾の速度
    clock = pg.time.Clock()
    tmr = 0

    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                return

        if kk_rct.colliderect(bb_rct):  # こうかとんと爆弾が衝突したら
            gameover(screen)
            return  # ゲームオーバー

        screen.blit(bg_img, [0, 0])

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]  # [横方向, 縦方向]
        for key, mv in DELTA.items():
            if key_lst[key]:
                sum_mv[0] += mv[0]  # 横移動量
                sum_mv[1] += mv[1]  # 縦移動量
        kk_rct.move_ip(sum_mv)
        if check_bound(kk_rct) != (True, True):  # 画面外に出たら更新前の位置に戻す
            kk_rct.move_ip(-sum_mv[0], -sum_mv[1])

        screen.blit(kk_img, kk_rct)
        bb_rct.move_ip(vx, vy)  # 爆弾の移動
        yoko, tate = check_bound(bb_rct)
        if not yoko:  # 横方向がはみ出たら
            vx *= -1  # vxの符号を反転する
        if not tate:  # 縦方向がはみ出たら
            vy *= -1  # vyの符号を反転する
        screen.blit(bb_img, bb_rct)  # 爆弾の描画
        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
































def get_kk_imgs() -> dict[tuple[int, int], pg.Surface]:
    """
    移動量の合計値タプルをキー，対応する向きに回転・反転させた
    こうかとん画像Surfaceを値とした辞書を返す関数
    戻り値：移動量タプルとこうかとんSurfaceの辞書
    """
    kk_img = pg.image.load("fig/3.png")
    kk_flip = pg.transform.flip(kk_img, True, False)  # 左右反転（右向きベース）

    kk_dict = {
        (0, 0): pg.transform.rotozoom(kk_img, 0, 0.9),      # キー押下がない場合（左向き）
        (+5, 0): pg.transform.rotozoom(kk_flip, 0, 0.9),    # 右
        (+5, -5): pg.transform.rotozoom(kk_flip, 45, 0.9),  # 右上
        (0, -5): pg.transform.rotozoom(kk_flip, 90, 0.9),   # 上
        (-5, -5): pg.transform.rotozoom(kk_img, -45, 0.9),  # 左上
        (-5, 0): pg.transform.rotozoom(kk_img, 0, 0.9),     # 左
        (-5, +5): pg.transform.rotozoom(kk_img, 45, 0.9),   # 左下
        (0, +5): pg.transform.rotozoom(kk_flip, -90, 0.9),  # 下
        (+5, +5): pg.transform.rotozoom(kk_flip, -45, 0.9), # 右下
    }
    return kk_dict

def main():
    pg.display.set_caption("逃げろ！こうかとん")
    screen = pg.display.set_mode((WIDTH, HEIGHT))
    bg_img = pg.image.load("fig/pg_bg.jpg")    
    kk_img = pg.transform.rotozoom(pg.image.load("fig/3.png"), 0, 0.9)
    kk_rct = kk_img.get_rect()
    kk_rct.center = 300, 200

    bb_img = pg.Surface((20, 20))   # 空のSurfaceの作成
    pg.draw.circle(bb_img, (255, 0, 0), (10, 10), 10)  # 赤い円
    bb_img.set_colorkey((0, 0, 0))  # 黒いのを透明に
    bb_rct = bb_img.get_rect()  # 爆弾Rectの取得
    bb_rct.centerx = random.randint(0, WIDTH)  # 爆弾の初期横座標
    bb_rct.centery = random.randint(0, HEIGHT)  # 爆弾の初期縦座標
    vx, vy = +5, +5  # 爆弾の速度
    clock = pg.time.Clock()
    tmr = 0
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: 
                return
        #if pg.display.update():
            #cc_lect =time.sleep(5)
        if kk_rct.colliderect(bb_rct):  # こうかとんと爆弾が衝突したら
            print("ゲームオーバー")
            gameover(screen)
            return  # ゲームオーバー
        screen.blit(bg_img, [0, 0]) 

        key_lst = pg.key.get_pressed()
        sum_mv = [0, 0]  # [横方向,縦方向]
        #if key_lst[pg.K_UP]:
         #   sum_mv[1] -= 5
        #if key_lst[pg.K_DOWN]:
          #  sum_mv[1] += 5
        #if key_lst[pg.K_LEFT]:
           # sum_mv[0] -= 5
        #if key_lst[pg.K_RIGHT]:
           # sum_mv[0] += 5
        for key, mv in DELTA.items():
            if key_lst[key]:
                sum_mv[0] += mv[0]  # 横移動量
                sum_mv[1] += mv[1]  # 縦移動量
        kk_rct.move_ip(sum_mv)
        if check_bound(kk_rct) != (True,True):  # 横か縦のどちらかがはみ出た場合、更新前の位置に戻す
            kk_rct.move_ip(-sum_mv[0],-sum_mv[1])  # 更新前の位置に戻す

        screen.blit(kk_img, kk_rct)
        bb_rct.move_ip(vx, vy)  # 爆弾の移動
        yoko, tate = check_bound(bb_rct)
        if not yoko:  # 横方向がはみ出たら
            vx *= -1  # vxの符号を反転する
        if not tate:  # 縦方向がはみ出たら
            vy *= -1  # vyの符号を反転する
        #kk_img = kk_imgs[tuple(sum_mv)]
        screen.blit(bb_img, bb_rct)  # 爆弾の壁画
        pg.display.update()
        tmr += 1
        clock.tick(50)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
