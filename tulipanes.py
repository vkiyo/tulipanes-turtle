import turtle as tu
import re
import docx
import random

source_file = "tulipanes.docx"


shapes = []
try:
    data = docx.Document(source_file)
    for paragraph in data.paragraphs:
        text = paragraph.text
        if not text.strip(): continue

        coord_matches = re.findall(r'\(([-+]?\d*\.\d+)\s*,\s*([-+]?\d*\.\d+)\)', text)
        color_matches = re.findall(r'(?<!\d)\(([-+]?\d*\.\d+)\s*,\s*([-+]?\d*\.\d+)\s*,\s*([-+]?\d*\.\d+)\)', text)

        if coord_matches and color_matches:
            path = [(float(x), -float(y)) for x, y in coord_matches]
            col = tuple(float(c) for c in color_matches[0])
            shapes.append({'path': path, 'color': col})
except Exception as e:
    print(f"Error: {e}")
    exit()

screen = tu.Screen()
screen.setup(width=1000, height=800)
screen.colormode(1.0)
screen.title("Tulipanes - Midnight Bloom")

# Set background to a very deep night blue/black
screen.bgcolor("#00050a") 

pen = tu.Turtle()
pen.hideturtle()
pen.speed(0)

def draw_stars(num_stars):
    tu.tracer(0, 0)
    star_pen = tu.Turtle()
    star_pen.hideturtle()
    star_pen.up()
    for _ in range(num_stars):
        x = random.randint(-500, 500)
        y = random.randint(-400, 400)
        size = random.uniform(0.5, 2.5)
        brightness = random.uniform(0.7, 1.0)
        star_pen.goto(x, y)
        star_pen.dot(size, (brightness, brightness, brightness))
    tu.update()

draw_stars(150)

#DRAWING LOOP 
tu.tracer(40, 0) # Smooth animation speed

for shape in shapes:
    col = shape['color']
    
    if col[0] > 0.98 and col[1] > 0.98 and col[2] > 0.98:
        continue

    pen.fillcolor(col)
    pen.pencolor(col)
    
    path = shape['path']
    if not path: continue

    pen.up()
    pen.goto(path[0])
    pen.down()
    
    pen.begin_fill()
    for x, y in path[1:]:
        pen.goto(x, y)
    pen.goto(path[0])
    pen.end_fill()

tu.update()
print("Drawing complete!")
tu.done()