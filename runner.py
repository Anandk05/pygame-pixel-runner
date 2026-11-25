from pathlib import Path
from random import choice, randint
from sys import exit

import pygame

BASE_DIR = Path(__file__).resolve().parent

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        player_walk_1 = pygame.image.load(str(BASE_DIR / "graphics/Player/player_walk_1.png")).convert_alpha()
        player_walk_2 = pygame.image.load(str(BASE_DIR / "graphics/Player/player_walk_2.png")).convert_alpha()
        self.player_walk = [player_walk_1,player_walk_2]
        self.player_index = 0
        self.player_jump = pygame.image.load(str(BASE_DIR / "graphics/Player/jump.png")).convert_alpha()

        self.image = self.player_walk[self.player_index]
        self.rect = self.image.get_rect(midbottom = (80,300))
        self.gravity = 0

        self.jump_sound = pygame.mixer.Sound(str(BASE_DIR / "audio/jump.mp3"))
        self.jump_sound.set_volume(0.7)

    def player_input(self):
        assert self.rect is not None
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and self.rect.bottom >= 300:
            self.gravity = -20
            self.jump_sound.play()

    def apply_gravity(self):
        assert self.rect is not None
        self.gravity += 1
        self.rect.y += self.gravity
        self.rect.bottom = min(self.rect.bottom, 300)

    def animation_state(self):
        assert self.rect is not None
        if self.rect.bottom < 300:
            self.image = self.player_jump
        else:
            self.player_index += 0.1
            if self.player_index >= len(self.player_walk): self.player_index = 0
            self.image = self.player_walk[int(self.player_index)]

    def reset(self):
        assert self.rect is not None
        self.player_index = 0
        self.image = self.player_walk[0]
        self.rect.midbottom = (80, 300)
        self.gravity = 0

    def update(self):
        self.player_input()
        self.apply_gravity()
        self.animation_state()

class Obstacle(pygame.sprite.Sprite):
    def __init__(self,type):
        super().__init__()

        if type == "fly":
            fly_1 = pygame.image.load(str(BASE_DIR / "graphics/Fly/Fly1.png")).convert_alpha()
            fly_2 = pygame.image.load(str(BASE_DIR / "graphics/Fly/Fly2.png")).convert_alpha()
            self.frames = [fly_1,fly_2]
            y_pos = 210
        else:
            snail_1 = pygame.image.load(str(BASE_DIR / "graphics/snail/snail3.png")).convert_alpha()
            snail_2 = pygame.image.load(str(BASE_DIR / "graphics/snail/snail4.png")).convert_alpha()
            self.frames = [snail_1, snail_2]
            y_pos = 300

        self.animation_index = 0
        self.image = self.frames[self.animation_index]
        self.rect = self.image.get_rect(midbottom = (randint(900,1100),y_pos))

    def animation_state(self):
        self.animation_index += 0.1
        if self.animation_index >= len(self.frames): self.animation_index = 0 
        self.image = self.frames[int(self.animation_index)]

    def update(self):
        self.animation_state()
        assert self.rect is not None
        self.rect.x -= 6
        self.destroy()

    def destroy(self):
        assert self.rect is not None
        if self.rect.x <= -100:
            self.kill()

def display_score():
    current_time = int(pygame.time.get_ticks() / 1000) - start_time
    score_surf = test_font.render(f"Score: {current_time}",False,(64,64,64))
    score_rect = score_surf.get_rect(center = (400,80))
    screen.blit(score_surf,score_rect)
    return current_time

def collision_sprite():
    if pygame.sprite.spritecollide(player_sprite, obstacle_group, False):
        obstacle_group.empty()
        return False
    else: return True

pygame.init()
screen = pygame.display.set_mode((800,400))
pygame.display.set_caption("Runner")
clock = pygame.time.Clock()
test_font = pygame.font.Font(str(BASE_DIR / "font/Pixeltype.ttf"), 50)
game_active = False
start_time = 0
score = 0
bg_music = pygame.mixer.Sound(str(BASE_DIR / "audio/music.wav"))
bg_music.set_volume(0.25)
bg_music.play(loops = -1)

#Groups
player_sprite = Player()
player = pygame.sprite.GroupSingle(player_sprite)

obstacle_group = pygame.sprite.Group()

sky_surf = pygame.image.load(str(BASE_DIR / "graphics/Sky.png")).convert()
ground_surf = pygame.image.load(str(BASE_DIR / "graphics/ground.png")).convert()

text_surf = test_font.render("Game On", False,(64,64,64))
text_rect = text_surf.get_rect(center = (400,20))

logo_surf = pygame.image.load(str(BASE_DIR / "graphics/AK6.png")).convert()

# intro screen
player_stand = pygame.image.load(str(BASE_DIR / "graphics/Player/player_stand.png")).convert_alpha()
player_stand = pygame.transform.scale2x(player_stand)
player_stand_rect = player_stand.get_rect(center = (400,150))

game_name = test_font.render("Runner",False,(111,196,169))
game_name_rect = game_name.get_rect(center = (400,30))

game_message = test_font.render("Press space to run",False,(111,196,169))
game_message_rect =game_message.get_rect(center = (400,280))

rerun_message = test_font.render("Press space to run again",False,(111,196,169))
rerun_message_rect =rerun_message.get_rect(center = (400,350))

# Timer
obstacle_timer = pygame.USEREVENT + 1
pygame.time.set_timer(obstacle_timer,1500)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if game_active:
            if event.type == obstacle_timer:
                obstacle_group.add(Obstacle(choice(["fly","snail","snail","snail"])))
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active = True
                start_time = int(pygame.time.get_ticks() / 1000)
                player_sprite.reset()

    if game_active:
        screen.blit(sky_surf,(0,0))
        screen.blit(ground_surf,(0,300))
        pygame.draw.rect(screen,"#c0e8ec",text_rect,)
        pygame.draw.rect(screen,"#c0e8ec",text_rect,10)
        screen.blit(text_surf,text_rect)
        screen.blit(logo_surf,(663,33))
        score = display_score()

        player.draw(screen)
        player.update()

        obstacle_group.draw(screen)
        obstacle_group.update()

        game_active = collision_sprite()
      
    else:
        screen.fill((94,129,162))
        screen.blit(player_stand,player_stand_rect)

        score_message = test_font.render(f"Your score: {score}",False,(111,196,169))
        score_message_rect = score_message.get_rect(center = (400,300))
        screen.blit(game_name,game_name_rect)
        if score == 0:
            screen.blit(game_message,game_message_rect)
        else:
            screen.blit(score_message,score_message_rect)
            screen.blit(rerun_message,rerun_message_rect)

    pygame.display.update()
    clock.tick(60)
