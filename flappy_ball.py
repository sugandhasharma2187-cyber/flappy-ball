import pgzrun, random
TITLE = "Flappy ball"
WIDTH = 1200
HEIGHT = 1000
R = random.randint(0,255)
G = random.randint(0,255)
B = random.randint(0,255)
CLR = R,G,B

#pixels per sec
GRAVITY = 2000.0

class Ball:
    def __init__(self,intial_x,initial_y):
        self.x = intial_x
        self.y = initial_y
        self.vx = 200 #velocity 
        self.vy = 0 #vy direction
        self.radius = 70

    def draw(self):
        pos = (self.x,self.y)
        screen.draw.filled_circle(pos,self.radius,CLR)

ball = Ball(70,120)

def draw():
    screen.clear()
    ball.draw()

def update(dt):
    uy = ball.vy
    ball.vy += GRAVITY * dt
    ball.y += (uy + ball.vy)
    ball.y += (uy + ball.vy) * 0.5 * dt

    #detect and handle the bounce
    if ball.y > HEIGHT - ball.radius:#we have bounced the ball
        ball.y = HEIGHT - ball.radius#we are fixing ball position
        """ball's y cordinate to touch the bottom of the screen"""
        ball.vy = -ball.vy * 0.9#inelelastic collision

    ball.x += ball.vx * dt
    if ball.x > WIDTH - 50 or ball.x < 50:
        ball.vx = -ball.vx

def on_key_down(key):
    if key == keys.SPACE:
        ball.vy = -900




pgzrun.go()
