from pygame import Rect
from pgzero.builtins import Actor, screen, keyboard, music, sounds


print("Game started")


WIDTH = 800
HEIGHT = 450

game_state = "menu"
music_on = True


class AnimatedSprite:
    def __init__(self, images, pos, speed=0.15):
        self.images = images
        self.frame = 0
        self.timer = 0
        self.speed = speed
        self.actor = Actor(images[0], pos=pos)

    def animate(self):
        self.timer += self.speed
        if self.timer >= 1:
            self.timer = 0
            self.frame = (self.frame + 1) % len(self.images)
            self.actor.image = self.images[self.frame]

    def draw(self):
        self.actor.draw()


class Player:
    def __init__(self):
        self.idle_images = ["character_pink_front"]
        self.walk_images = [
            "character_pink_walk_a",
            "character_pink_walk_b"
        ]
        self.jump_image = "character_pink_jump"

        self.sprite = AnimatedSprite(self.idle_images, (100, 350))
        self.velocity_y = 0
        self.on_ground = True

    def update(self):
        moving = False

        if keyboard.right:
            self.sprite.actor.x += 3
            moving = True
        if keyboard.left:
            self.sprite.actor.x -= 3
            moving = True

        if keyboard.space and self.on_ground:
            self.velocity_y = -10
            self.on_ground = False
            sounds.jump.play()

        self.velocity_y += 0.5
        self.sprite.actor.y += self.velocity_y

        if self.sprite.actor.y >= 350:
            self.sprite.actor.y = 350
            self.velocity_y = 0
            self.on_ground = True

        if not self.on_ground:
            self.sprite.actor.image = self.jump_image
        elif moving:
            self.sprite.images = self.walk_images
            self.sprite.animate()
        else:
            self.sprite.images = self.idle_images
            self.sprite.actor.image = self.idle_images[0]

    def draw(self):
        self.sprite.draw()


class Enemy(AnimatedSprite):
    def __init__(self, x_start, x_end):
        super().__init__(
            ["block_fall", "block_idle"],
            (x_start, 350),
            speed=0.2
        )
        self.left = x_start
        self.right = x_end
        self.direction = 2

    def update(self):
        self.actor.x += self.direction
        if self.actor.x <= self.left or self.actor.x >= self.right:
            self.direction *= -1
        self.animate()


player = Player()
enemies = [
    Enemy(300, 500),
    Enemy(600, 750)
]

start_button = Actor("block_blue", center=(400, 220))
music_button = Actor("block_blue", center=(400, 280))
exit_button = Actor("block_blue", center=(400, 340))


def draw():
    screen.clear()

    if game_state == "menu":
        start_button.draw()
        music_button.draw()
        exit_button.draw()

        screen.draw.text("START", center=start_button.center, color="black")
        screen.draw.text("MUSIC", center=music_button.center, color="black")
        screen.draw.text("EXIT", center=exit_button.center, color="black")

    elif game_state == "game":
        player.draw()
        for enemy in enemies:
            enemy.draw()


def update():
    if game_state == "game":
        player.update()
        for enemy in enemies:
            enemy.update()
            if player.sprite.actor.colliderect(enemy.actor):
                reset_game()


def on_mouse_down(pos):
    global game_state, music_on

    if game_state == "menu":
        if start_button.collidepoint(pos):
            game_state = "game"
            if music_on:
                music.play("music")

        elif music_button.collidepoint(pos):
            music_on = not music_on
            if not music_on:
                music.stop()

        elif exit_button.collidepoint(pos):
            exit()


def reset_game():
    player.sprite.actor.pos = (100, 350)


import pgzrun
pgzrun.go()