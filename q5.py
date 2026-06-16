# hw5_q5.py
from graphics import *

# 1. The required math function from the instructions
def calculate_next_logistic(k, x):
    value = k * x * (1 - x)
    return value

def main():
    win = GraphWin("Face", 900, 900)
    win.setCoords(0,0,10,10)
    
    # Your original face code
    head = Oval(Point(1.5,0.75), Point(8.5,9.25))
    head.draw(win)

    c = Circle(Point(4.1, 6.75), .75)
    c.draw(win)

    c2 = c.clone()
    c2.move(2, 0)
    c2.draw(win)

    mouth = Rectangle(Point(3,3),Point(7,4))
    mouth.draw(win)

    teeth = Rectangle(Point(3,3), Point(3.5, 4))
    teeth.draw(win)

    # Your teeth loop
    for i in range (7):
        t2 = teeth.clone()
        t2.move(.5, 0)
        t2.draw(win)
        teeth = t2

    lip = Line(Point(3,3.5), Point(7,3.5))
    lip.draw(win)

    # 2. The new loop using our math function to draw points inside the mouth
    k_rate = 3.9
    x_val = 0.5
    
    for i in range(50):
        # Call our function to update the math number
        x_val = calculate_next_logistic(k_rate, x_val)
        
        # Turn that number into a dot inside the mouth area
        dot_x = 3 + (i / 50) * 4
        dot_y = 3 + x_val
        
        dot = Point(dot_x, dot_y)
        dot.setFill("blue")
        dot.draw(win)

    win.getMouse()
    win.close()

if __name__ == "__main__":
    main()