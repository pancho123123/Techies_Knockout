import pygame, random, math

WIDTH = 1200
HEIGHT = 700

BLACK = (0, 0, 0)
WHITE = ( 255, 255, 255)
GREEN = (0, 255, 0)
RED = ( 255, 0, 0) 
BLUE = (0,0,255)
YELLOW = (255,255,0)

pygame.init()
pygame.mixer.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Techies Knock Out")
clock = pygame.time.Clock()

def draw_text(surface, text, size, x, y, color):
    font = pygame.font.SysFont("serif", size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    surface.blit(text_surface, text_rect)

def draw_hp_bar(surface, x, y, percentage, color, height):
    BAR_LENGTH = 50
    BAR_HEIGHT = height
    fill = (max(0, percentage) / 100) * BAR_LENGTH
    bg_rect = pygame.Rect(x,y, BAR_LENGTH,BAR_HEIGHT)
    border = pygame.Rect(x, y, BAR_LENGTH, BAR_HEIGHT)
    pygame.draw.rect(surface,(0,0,0),bg_rect)
    fill_rect = pygame.Rect(x, y, fill, BAR_HEIGHT)
    pygame.draw.rect(surface, color, fill_rect)
    pygame.draw.rect(surface, BLACK, border, 1)

def draw_mana_bar(surface, x, y, percentage):
    BAR_LENGTH = 100
    BAR_HEIGHT = 4
    fill = (percentage / 100) * BAR_LENGTH
    border = pygame.Rect(x, y, BAR_LENGTH, BAR_HEIGHT)
    fill = pygame.Rect(x, y, fill, BAR_HEIGHT)
    pygame.draw.rect(surface, BLUE, fill)
    pygame.draw.rect(surface, BLACK, border, 1)

def empujar_jugadores(self, jugadores, radio):
    
    for j in jugadores:
        dx = j.rect.centerx - self.rect.centerx
        dy = j.rect.centery - self.rect.centery
        distancia = math.hypot(dx, dy)
        if distancia > radio or distancia == 0:
            continue
        dx_normal = dx / distancia
        dy_normal = dy / distancia
        t = distancia / radio
        FUERZA_MAX = 900
        fuerza = FUERZA_MAX * (1 - t) ** 0.5
        fuerza = min(fuerza, 900)
        #fuerza = 1.5 * (1 - distancia / radio) #fuerza empuje
        j.vx += dx_normal * fuerza
        j.vy += dy_normal * fuerza
        j.hp -= 8
        print(j.hp)

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y, controls, color_bar, name):
        super().__init__()
        self.imageleft = pygame.image.load("img/left.png").convert()
        self.imageright = pygame.image.load("img/right.png").convert()
        self.imageup = pygame.image.load("img/up.png").convert()
        self.imagedown = pygame.image.load("img/down.png").convert()
        self.imagerightup = pygame.image.load("img/riup.png").convert()
        self.imagerightdown = pygame.image.load("img/rigdow.png").convert()
        self.imageleftup = pygame.image.load("img/lefup.png").convert()
        self.imageleftdown = pygame.image.load("img/lefdow.png").convert()
        self.image = random.choice([self.imageleft,self.imageup,self.imagedown, self.imageright])
        self.image.set_colorkey(WHITE)
        self.rect = self.image.get_rect(center=(x, y))
        self.hp = 100
        self.vx = 0
        self.vy = 0
        self.speed = 220
        self.mana = 100
        self.last_mine_time = -3000
        self.controls = controls # Dictionary of keys
        self.bar_color = color_bar
        self.mine_list = []
        self.name = name

    def update(self,dt):
        if self.hp <= 0:
            self.kill()
            if self in jugadores:
                jugadores.remove(self)
            return
        input_x = 0
        input_y = 0
        keys = pygame.key.get_pressed()
        now = pygame.time.get_ticks()

         # Movement logic
        #dx, dy = 0, 0
        if keys[self.controls['left']]: 
            input_x = -1 
            self.image = self.imageleft
        if keys[self.controls['right']]: 
            input_x = 1 
            self.image = self.imageright
        if keys[self.controls['up']]: 
            input_y = -1 
            self.image = self.imageup
        if keys[self.controls['down']]: 
            input_y = 1     
            self.image = self.imagedown
        if input_x == 0 and input_y == 1:
            self.image = self.imagedown
        if input_x == 0 and input_y == -1:
            self.image = self.imageup
        if input_x == 1 and input_y == 0:
            self.image = self.imageright
        if input_x == -1 and input_y == 0:
            self.image = self.imageleft
        if input_x == 1 and input_y == 1:
            self.image = self.imagerightdown
        if input_x == 1 and input_y == -1:
            self.image = self.imagerightup
        if input_x == -1 and input_y == 1:
            self.image = self.imageleftdown
        if input_x == -1 and input_y ==-1:
            self.image = self.imageleftup
        self.image.set_colorkey(WHITE)
#        if input_x != 0 or input_y != 0:
#            walk_sound.play()
        

        
        self.rect.x += input_x * self.speed  * dt 
        self.rect.y += input_y * self.speed  * dt 

        y_arriba = 60
        y_abajo = 590

        izq_arriba = 370
        izq_abajo = 270

        der_arriba = 1000
        der_abajo = 1200

        t = (self.rect.centery - y_arriba) / (y_abajo - y_arriba)
        t = max(0,min(1, t))

        limite_izq = izq_arriba + (izq_abajo - izq_arriba) * t
        limite_der = der_arriba + (der_abajo - der_arriba) * t

        if self.rect.left < limite_izq:
            self.rect.left = limite_izq
        if self.rect.right > limite_der:
            self.rect.right = limite_der
    
            
        if self.rect.top < 60:
            self.rect.top = 60
        if self.rect.bottom > 590:
            self.rect.bottom = 590
        
        self.rect.x += self.vx * dt
        self.rect.y += self.vy * dt

        self.vx *=0.90
        self.vy *=0.90

        if abs(self.vx) <5:
            self.vx = 0
        if abs(self.vy) <5:
            self.vy = 0
    
        if self.rect.left < 100 or self.rect.right > 1200 or self.rect.top < 50 or self.rect.bottom > 700:
            self.kill()
            if self in jugadores:
                jugadores.remove(self)

    def mine(self):
        now = pygame.time.get_ticks()
        if now - self.last_mine_time >= 3000:
            load_sound.play()
            mine = Mine(self.rect.centerx,self.rect.centery)
            all_sprites.add(mine)
            self.mine_list.append(mine)
            self.last_mine_time = pygame.time.get_ticks()

    def detonate(self):
        if len(self.mine_list) > 0:
            exp_sound.play()
            self.mine_list[-1].detonate()
            empujar_jugadores(self.mine_list[-1],jugadores,150)
            self.mine_list.remove(self.mine_list[-1])

class Mine(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("img/1.png").convert()
        self.image1 = pygame.image.load("img/1.png").convert()
        self.image2 = pygame.image.load("img/2.png").convert()
        self.image3 = pygame.image.load("img/3.png").convert()
        self.image4 = pygame.image.load("img/4.png").convert()
        self.rect = self.image.get_rect(center=(x, y))
        if x < 500 and y < 350:
            self.image = self.image1
        elif x < 500 and y > 350:
            self.image = self.image2
        elif x > 500 and y < 350:
            self.image = self.image4
        else:
            self.image = self.image3
        self.image.set_colorkey(WHITE)
    def detonate(self):
        self.kill()
        explosion = Explosion(self.rect.center)
        negro = Negro(self.rect.centerx,self.rect.bottom)
        all_sprites.add(negro, explosion)
        

class Explosion(pygame.sprite.Sprite):
    def __init__(self, center):
        super().__init__()
        self.image = explosion_anim[0]
        self.rect = self.image.get_rect()
        self.rect.center = center 
        self.frame = 0
        self.last_update = pygame.time.get_ticks()
        self.frame_rate = 50 # VELOCIDAD DE LA EXPLOSION

    def update(self):
        now = pygame.time.get_ticks()
        if now - self.last_update > self.frame_rate:
            self.last_update = now
            self.frame += 1
            if self.frame == len(explosion_anim):
                self.kill()
            else:
                center = self.rect.center
                self.image = explosion_anim[self.frame]
                self.rect = self.image.get_rect()
                self.rect.center = center

class Negro(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image1 = pygame.image.load("img/neg.png").convert()
        self.image2 = pygame.image.load("img/negg.png").convert()
        self.image3 = pygame.image.load("img/negro.png").convert()
        self.image4 = pygame.image.load("img/ne.png").convert()
        self.image5 = pygame.image.load("img/nee.png").convert()
        self.image = random.choice([self.image1, self.image2,self.image3,self.image4,self.image5])
        self.image.set_colorkey(WHITE) 
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        self.start_time = pygame.time.get_ticks()

    def update(self):
        now = pygame.time.get_ticks() - self.start_time
        if now >= 6000:
            self.kill()


def show_game_over_screen(player):
    screen.fill(BLACK) 
    if len(players) == 1:  
        draw_text(screen, " {} WINS".format(player.name), 20, WIDTH // 2, HEIGHT // 2 - 50, WHITE)
        draw_text(screen, "Press Q", 20, WIDTH // 2, HEIGHT // 2 +50, WHITE)
    else:
        draw_text(screen, " DRAW ", 20, WIDTH // 2, HEIGHT // 2 - 50, WHITE)
        draw_text(screen, "Press Q", 20, WIDTH // 2, HEIGHT // 2 +50, WHITE)

    pygame.display.flip()
    waiting = True
    while waiting:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    waiting = False


####----------------EXPLOSTION IMAGENES --------------
explosion_anim = []
for i in range(26):
    file = "img/exp/{}.png".format(i+1)
    img = pygame.image.load(file).convert()
    img.set_colorkey(WHITE)
    #img_scale = pygame.transform.scale(img, (70,70))
    explosion_anim.append(img)

exp_sound = pygame.mixer.Sound("sound/exp.wav")
walk_sound = pygame.mixer.Sound("sound/walk.wav")
load_sound = pygame.mixer.Sound("sound/load.wav")


all_sprites = pygame.sprite.Group()
players = pygame.sprite.Group()
bullets = pygame.sprite.Group()
jugadores = []

# Controls
p1 = Player(570, 300, {'up':pygame.K_w, 'down':pygame.K_s, 'left':pygame.K_a, 'right':pygame.K_d, 'mine':pygame.K_e, 'detonate':pygame.K_q}, GREEN, "Player 1")
p2 = Player(870, 300, {'up':pygame.K_UP, 'down':pygame.K_DOWN, 'left':pygame.K_LEFT, 'right':pygame.K_RIGHT, 'mine':pygame.K_p, 'detonate':pygame.K_RSHIFT}, YELLOW, "Player 2")
p3 = Player(720, 250, {'up':pygame.K_t, 'down':pygame.K_g, 'left':pygame.K_f, 'right': pygame.K_h, 'mine': pygame.K_y, 'detonate':pygame.K_r}, BLUE, "Player 3")
p4 = Player(720, 350, {'up':pygame.K_i, 'down':pygame.K_k, 'left':pygame.K_j, 'right': pygame.K_l, 'mine': pygame.K_o, 'detonate':pygame.K_u}, RED, "Player 4")

players.add(p1, p2, p3, p4)
#all_sprites.add(p1, p2, p3, p4)
jugadores.append(p1)
jugadores.append(p2)
jugadores.append(p3)
jugadores.append(p4)
start_time = pygame.time.get_ticks()


fond = pygame.transform.scale(pygame.image.load("img/fond.png"),(1200,700)).convert()

run = True
while run:
    dt = clock.tick(60) / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            pygame.quit()
        for p in players:
            if event.type == pygame.KEYDOWN:
                if event.key == p.controls['mine']:
                        p.mine()
                if event.key == p.controls['detonate']:
                        p.detonate()

    if len(players) < 2:
        show_game_over_screen(jugadores[0])
            
    all_sprites.update()
    players.update(dt)
    screen.blit(fond,(0,0))
    all_sprites.draw(screen)
    players.draw(screen)
    for p in players:
        if p.hp > 0:
            draw_hp_bar(screen, p.rect.x, p.rect.y - 10, p.hp, p.bar_color, 6)
    pygame.display.update()

