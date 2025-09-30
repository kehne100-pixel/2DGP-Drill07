from pico2d import *
import random

# Ball class
class Ball:
    def __init__(self):
        if random.randint(0, 1) == 0:
            self.image = load_image('ball21x21.png')
            self.size = 21
        else:
            self.image = load_image('ball41x41.png')
            self.size = 41
        self.x = random.randint(50, 750)
        self.y = 599
        self.speed = random.randint(5, 15)

    def update(self):
        if self.y > self.size // 2 + 30:
            self.y -= self.speed
            if self.y < self.size // 2 + 30:
                self.y = self.size // 2 + 30

    def draw(self):
        self.image.draw(self.x, self.y)


# Grass class
class Grass:
    def __init__(self):
        self.image = load_image('grass.png')

    def update(self):
        pass

    def draw(self):
        self.image.draw(400, 30)


# Boy class
class Boy:
    def __init__(self):
        self.x = random.randint(100, 700)
        self.y = 90
        self.frame = 0
        self.image = load_image('run_animation.png')

    def update(self):
        self.frame = (self.frame + 1) % 8
        self.x += 5
        if self.x > 800:
            self.x = 0

    def draw(self):
        frame_width = self.image.w // 8
        frame_height = self.image.h
        self.image.clip_draw(self.frame * frame_width, 0, frame_width, frame_height, self.x, self.y)


# Zombie class
class Zombie:
    def __init__(self):
        self.x, self.y = 100, 170
        self.frame = 0
        self.image = load_image('zombie_run_animation.png')

    def update(self):
        self.frame = (self.frame + 1) % 10
        self.x += 2
        if self.x > 800:
            self.x = 0

    def draw(self):
        frame_width = self.image.w // 10
        frame_height = self.image.h
        self.image.clip_draw(self.frame * frame_width, 0, frame_width, frame_height,
                             self.x, self.y, frame_width // 2, frame_height // 2)


# Game loop functions
def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False


def reset_world():
    global world
    world = []
    grass = Grass()
    world.append(grass)
    boys = [Boy() for _ in range(5)]
    world += boys
    zombie = Zombie()
    world.append(zombie)
    balls = [Ball() for _ in range(20)]
    world += balls


def update_world():
    for game_object in world:
        game_object.update()


def render_world():
    clear_canvas()
    for game_object in world:
        game_object.draw()
    update_canvas()


# Main
open_canvas()
running = True
world = []
reset_world()

while running:
    update_world()
    render_world()
    handle_events()
    delay(0.05)

close_canvas()
