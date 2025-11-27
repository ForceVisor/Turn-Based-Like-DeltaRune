import pygame

pygame.init()
clock = pygame.time.Clock()
fps = 60

bottom_panel = 150
screen_width = 800
screen_height = 400 + bottom_panel

screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Battle")

#load images
#backgroundimages
background_img = pygame.image.load("img/background/background battle.jpg").convert_alpha()
#panel img
panel_img = pygame.image.load("img/panel/panel2.jpeg").convert_alpha()
#funciton for drawing background
def draw_bg():
    bg_scaled = pygame.transform.scale(background_img, (screen_width, screen_height))
    screen.blit(bg_scaled, (0, 0))
#def draw panel
def draw_panel():
    panel_scaled = pygame.transform.scale(panel_img, (screen_width, bottom_panel))
    screen.blit(panel_scaled, (0, screen_height - bottom_panel))
#fihter class
class Fighter:
    def __init__(self, x, y, name, max_hp, strength, potions):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.strength = strength
        self.potions = potions
        self.alive = True
        self.animation_list = []
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
        for i in range(6):
            img = pygame.image.load(f"img/player 1/{self.name}/idle/{i}.png").convert_alpha()
            img = pygame.transform.scale(img,(img.get_width() * 3, img.get_height() *3))
            self.animation_list.append(img)
        self.image = self.animation_list[self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
    def update(self):
        animation_cooldown = 100
        #handle animation
        #update image
        self.image = self.animation_list[self.frame_index]
        #check if enough time has passed since last update
        if pygame.time.get_ticks() - self.update_time > animation_cooldown:
            self.update_time = pygame.time.get_ticks()
            self.frame_index += 1
            #if the animation has run out reset back to the start
        if self.frame_index >= len(self.animation_list):
            self.frame_index = 0

    def draw(self):
        screen.blit(self.image, self.rect)
#player 1

knight = Fighter(100, 260, "Knight", 30, 10, 3)
tanker = Fighter(200, 260, "Tanker", 50, 6, 1)
#healer = Fighter(300, 260, "Healer", 50, 6, 1)
class Fighter:
    def __init__(self, x, y, name, max_hp, strength, potions):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.strength = strength
        self.potions = potions
        self.alive = True
        self.animation_list = []
        self.frame_index = 0
        self.update_time = pygame.time.get_ticks()
        for i in range(6):
            img = pygame.image.load(f"img/player 2/{self.name}/idle/{i}.png").convert_alpha()
            img = pygame.transform.scale(img,(img.get_width() * 3, img.get_height() *3))
            self.animation_list.append(img)
        self.image = self.animation_list[self.frame_index]
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)

    def update(self):
        animation_cooldown = 100
        #handle animation
        #update image
        self.image = self.animation_list[self.frame_index]
        #check if enough time has passed since last update
        if pygame.time.get_ticks() - self.update_time > animation_cooldown:
            self.update_time = pygame.time.get_ticks()
            self.frame_index += 1
            #if the animation has run out reset back to the start
        if self.frame_index >= len(self.animation_list):
            self.frame_index = 0
    def draw(self):
        screen.blit(self.image, self.rect)
#player 2
knight2 = Fighter(700, 270, "Knight2", 30, 10, 3)
tanker2 = Fighter(600, 270, "Tanker2", 50, 6, 1)
#song

run = True
while run:
    clock.tick(fps)
    #draw background
    draw_bg()
    #draw panel
    draw_panel()
    #draw fighters
    knight.update()
    tanker.update()
    knight2.update()
    tanker2.update()
    knight.draw()
    tanker.draw()
    knight2.draw()
    tanker2.draw()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
    pygame.display.update()
pygame.quit()
