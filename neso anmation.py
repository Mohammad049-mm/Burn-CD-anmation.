import pygame
import math
import sys

pygame.init()
WIDTH, HEIGHT = 1040, 280
SCALE_AA = 2
screen = pygame.display.set_mode((WIDTH, HEIGHT))
canvas = pygame.Surface((WIDTH * SCALE_AA, HEIGHT * SCALE_AA), pygame.SRCALPHA)
pygame.display.set_caption("Modern Optical Burn Transfer")
clock = pygame.time.Clock()

# Edle Farbpalette
BG_TOP = (248, 249, 252)
BG_BOT = (234, 237, 244)
MAC_ALUMINUM = (212, 216, 224)
MAC_STAND_DARK = (178, 183, 194)
MAC_BEZEL = (24, 24, 28)
FILE_WHITE = (255, 255, 255)
FILE_BORDER = (205, 210, 222)
NERO_RED = (238, 34, 48)

def draw_gradient_bg(surf):
    w, h = surf.get_size()
    for y in range(0, h, 4):
        ratio = y / h
        r = int(BG_TOP[0] * (1 - ratio) + BG_BOT[0] * ratio)
        g = int(BG_TOP[1] * (1 - ratio) + BG_BOT[1] * ratio)
        b = int(BG_TOP[2] * (1 - ratio) + BG_BOT[2] * ratio)
        pygame.draw.rect(surf, (r, g, b), (0, y, w, 4))

def draw_modern_mac(surf, x, y):
    sh_surf = pygame.Surface((260, 40), pygame.SRCALPHA)
    pygame.draw.ellipse(sh_surf, (180, 186, 200, 90), (0, 6, 260, 28))
    pygame.draw.ellipse(sh_surf, (160, 166, 182, 110), (45, 11, 170, 18))
    surf.blit(sh_surf, (x - 110, y + 66))

    stand_pts = [(x + 8, y + 36), (x + 32, y + 36), (x + 40, y + 74), (x + 0, y + 74)]
    pygame.draw.polygon(surf, MAC_STAND_DARK, stand_pts)
    pygame.draw.polygon(surf, MAC_ALUMINUM, [(x + 11, y + 36), (x + 29, y + 36), (x + 35, y + 74), (x + 5, y + 74)])
    pygame.draw.rect(surf, (195, 200, 210), (x - 10, y + 72, 60, 6), border_radius=3)

    pygame.draw.rect(surf, MAC_BEZEL, (x - 54, y - 54, 148, 96), border_radius=14)
    pygame.draw.rect(surf, MAC_ALUMINUM, (x - 54, y + 24, 148, 18), border_bottom_left_radius=14, border_bottom_right_radius=14)
    pygame.draw.rect(surf, (65, 68, 76), (x - 52, y - 52, 144, 92), width=2, border_radius=13)

    scr_rect = pygame.Rect(x - 47, y - 47, 134, 70)
    pygame.draw.rect(surf, (35, 95, 235), scr_rect, border_radius=7)
    wave_surf = pygame.Surface((134, 70), pygame.SRCALPHA)
    pygame.draw.ellipse(wave_surf, (80, 165, 255, 190), (-20, 26, 174, 65))
    pygame.draw.ellipse(wave_surf, (145, 210, 255, 160), (20, 38, 130, 50))
    surf.blit(wave_surf, (x - 47, y - 47))

    pygame.draw.rect(surf, (255, 255, 255, 210), (x - 16, y + 14, 72, 7), border_radius=4)

def draw_white_file(surf, x, y, scale=1.0, tilt_deg=0.0):
    if scale <= 0.04:
        return
    w = int(50 * scale)
    h = int(62 * scale)
    fold = int(14 * scale)
    pad = 24
    f_surf = pygame.Surface((w + pad * 2, h + pad * 2), pygame.SRCALPHA)

    rx, ry = pad, pad
    pygame.draw.rect(f_surf, (165, 172, 190, 95), (rx + int(4 * scale), ry + int(8 * scale), w, h), border_radius=int(7 * scale))

    pts = [
        (rx, ry),
        (rx + w - fold, ry),
        (rx + w, ry + fold),
        (rx + w, ry + h),
        (rx, ry + h)
    ]
    pygame.draw.polygon(f_surf, FILE_WHITE, pts)
    pygame.draw.polygon(f_surf, FILE_BORDER, pts, 2)

    if scale > 0.42:
        line_x = rx + int(9 * scale)
        line_w = w - int(20 * scale)
        pygame.draw.rect(f_surf, (65, 145, 250), (line_x, ry + int(15 * scale), int(line_w * 0.5), max(2, int(3.5 * scale))), border_radius=2)
        for i in range(3):
            ly = ry + int((25 + i * 9) * scale)
            curr_w = line_w if i < 2 else int(line_w * 0.68)
            pygame.draw.rect(f_surf, (205, 212, 224), (line_x, ly, curr_w, max(2, int(3 * scale))), border_radius=2)

    if fold > 3:
        ear = [(rx + w - fold, ry), (rx + w - fold, ry + fold), (rx + w, ry + fold)]
        pygame.draw.polygon(f_surf, (230, 235, 245), ear)
        pygame.draw.polygon(f_surf, FILE_BORDER, ear, 2)

    rotated = pygame.transform.rotozoom(f_surf, tilt_deg, 1.0)
    rect = rotated.get_rect(center=(int(x), int(y)))
    surf.blit(rotated, rect.topleft)

def draw_trail_particles(surf, start_x, end_x, base_y, progress):
    for i in range(1, 7):
        p = progress - i * 0.022
        if 0.05 < p < 0.95:
            px = start_x + (end_x - start_x) * p
            py = base_y - math.sin(p * math.pi) * (32 * SCALE_AA)
            alpha = max(0, min(255, int(150 * (1 - i / 7))))
            r = max(2, int((7 - i) * 1.1))
            dot = pygame.Surface((r * 4, r * 4), pygame.SRCALPHA)
            pygame.draw.circle(dot, (90, 165, 255, alpha), (r * 2, r * 2), r)
            surf.blit(dot, (int(px - r * 2), int(py - r * 2)))

def draw_modern_cd(surf, cx, cy, angle, pulse, ripple):
    radius = 68
    sh_surf = pygame.Surface((180, 36), pygame.SRCALPHA)
    pygame.draw.ellipse(sh_surf, (175, 182, 198, 100), (0, 4, 180, 26))
    surf.blit(sh_surf, (cx - 90, cy + 68))

    if 0.01 < ripple < 1.0:
        rip_r = int(radius + ripple * 36)
        rip_alpha = max(0, min(255, int((1.0 - ripple) * 130)))
        rip_surf = pygame.Surface((rip_r * 2 + 10, rip_r * 2 + 10), pygame.SRCALPHA)
        pygame.draw.circle(rip_surf, (240, 45, 55, rip_alpha), (rip_r + 5, rip_r + 5), rip_r, width=4)
        surf.blit(rip_surf, (cx - rip_r - 5, cy - rip_r - 5))

    pygame.draw.circle(surf, (216, 221, 232), (cx, cy), radius)

    prism_colors = [(165, 210, 255), (195, 185, 255), (165, 235, 245)]
    for idx, col in enumerate(prism_colors):
        for side in (0, math.pi):
            a1 = angle + side + idx * 0.28 - 0.18
            a2 = angle + side + idx * 0.28 + 0.18
            p1 = (cx + math.cos(a1) * (radius - 2), cy + math.sin(a1) * (radius - 2))
            p2 = (cx + math.cos(a2) * (radius - 2), cy + math.sin(a2) * (radius - 2))
            pygame.draw.polygon(surf, col, [(cx, cy), p1, p2])

    pygame.draw.circle(surf, (185, 192, 208), (cx, cy), radius, 2)

    glow_r = int(42 + pulse * 10)
    glow_surf = pygame.Surface((glow_r * 2, glow_r * 2), pygame.SRCALPHA)
    pygame.draw.circle(glow_surf, (245, 50, 60, 75), (glow_r, glow_r), glow_r)
    surf.blit(glow_surf, (cx - glow_r, cy - glow_r))

    red_r = int(32 + pulse * 5)
    pygame.draw.circle(surf, NERO_RED, (cx, cy), red_r)
    pygame.draw.circle(surf, (255, 105, 110), (cx, cy), int(red_r * 0.72))

    pygame.draw.circle(surf, (238, 241, 247), (cx, cy), 18)
    pygame.draw.circle(surf, BG_BOT, (cx, cy), 10)
    pygame.draw.circle(surf, (185, 192, 205), (cx, cy), 10, 2)

t = 0.0
ripple_progress = 0.0
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    draw_gradient_bg(canvas)

    t += 0.0042

    mac_x, mac_y = 140 * SCALE_AA, (HEIGHT // 2) * SCALE_AA
    cd_x, cd_y = 900 * SCALE_AA, (HEIGHT // 2) * SCALE_AA

    start_x = mac_x + 48 * SCALE_AA
    end_x = cd_x
    base_y = (HEIGHT // 2) * SCALE_AA

    total_pulse = 0.0
    files_to_draw = []

    for offset in (0.0, 0.5):
        progress = (t + offset) % 1.0
        file_x = start_x + (end_x - start_x) * progress
        file_y = base_y - math.sin(progress * math.pi) * (32 * SCALE_AA)

        scale = 0.08 + 1.42 * (math.sin(progress * math.pi) ** 0.72)
        tilt = math.cos(progress * math.pi) * -12.0

        draw_trail_particles(canvas, start_x, end_x, base_y, progress)
        files_to_draw.append((file_x, file_y, scale, tilt))

        if progress > 0.91:
            p = max(0.0, math.sin((progress - 0.91) * math.pi * 11))
            total_pulse = max(total_pulse, p)
            if progress > 0.96:
                ripple_progress = 0.02

    if 0.0 < ripple_progress < 1.0:
        ripple_progress = min(1.0, ripple_progress + 0.025)
        if ripple_progress >= 1.0:
            ripple_progress = 0.0

    draw_modern_mac(canvas, mac_x, mac_y)
    draw_modern_cd(canvas, cd_x, cd_y, angle=t * 14.0, pulse=total_pulse, ripple=ripple_progress)
    for fx, fy, fs, ft in files_to_draw:
        draw_white_file(canvas, fx, fy, scale=fs, tilt_deg=ft)

    smooth_surf = pygame.transform.smoothscale(canvas, (WIDTH, HEIGHT))
    screen.blit(smooth_surf, (0, 0))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
