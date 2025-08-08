import pgzrun, random
TITLE = "Pokeball and the Pikachu"
HEIGHT = 340
WIDTH = 475

poke = Actor("poke")
poke.pos = 200,200

pika = Actor("pika")
pika.pos = 200,100
score = 0

gameover = False

def draw():
    screen.blit("ground",(0,0))
    poke.draw()
    pika.draw()
    screen.draw.text("Score = "+str(score),(10,10))
    if gameover:
        screen.fill("black")
        screen.draw.text("Times up your final score is:" + str(score),midtop = (200,20),color = "white",fontsize = 38)
def update():
    global score
    if keyboard.a:
        poke.x -= 2
    if keyboard.d:
        poke.x += 2
    if keyboard.w:
        poke.y -= 2
    if keyboard.s:
        poke.y += 2
    pikacollected = poke.colliderect(pika)
    if pikacollected:
        pika.x = random.randint(50,350)
        pika.y = random.randint(50,350)
        score += 10

def timesup():
    global gameover
    gameover = True
clock.schedule(timesup,60.0)
pgzrun.go()
