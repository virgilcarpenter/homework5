# hw5_q4.py
from graphics import *
import math

def draw_ngon(n, radius=100):
    # Calculate the angle between each side in degrees, then convert to radians
    angle_step = 360 / n
    angle_radians = math.radians(angle_step)
    
    # Create an empty list to store the vertices of the polygon
    vertices = []
    
    # Use a loop to iterate over the number of sides
    for i in range(n):
        # Calculate the angle for the current vertex
        theta = i * angle_radians
        
        # Calculate the x and y coordinate of each vertex
        x = radius * math.cos(theta)
        y = radius * math.sin(theta)
        
        vertices.append(Point(x, y))
        
    # Create a polygon using the list of vertices
    poly = Polygon(vertices)
    poly.setFill("lightblue")
    poly.setOutline("black")
    
    # Return the polygon object to the caller
    return poly

def wait_for_click_and_draw(win, steps_box, button_rect, button_label):
    # Wait for the user to click in the window
    win.getMouse()
    
    # Retrieve the number of sides from the Entry box
    num_sides = int(steps_box.getText())
    
    # Call the n-gon algorithm to build the polygon shape
    polygon_shape = draw_ngon(num_sides)
    
    # Draw the polygon in the window
    polygon_shape.draw(win)
    
    # Change the button to say exit and shift the color
    button_label.setText("Exit")
    button_rect.setFill("salmon")
    
    # Wait for one final click anywhere to close the window
    win.getMouse()

def main():
    # Setup the window
    win = GraphWin("Problem 4: Dynamic Polygon", 600, 500)
    
    # Center the coordinates so (0,0) is in the middle of the drawing area
    # and leave a left margin (-200 to -100) for our controls
    win.setCoords(-200, -150, 150, 150)
    
    # Labeled text Entry area for the number of sides
    Text(Point(-150, 50), "Sides (n):").draw(win)
    steps_box = Entry(Point(-150, 20), 5)
    steps_box.setText("5") # Default value
    steps_box.draw(win)
    
    # Create a graph button
    button_rect = Rectangle(Point(-180, -30), Point(-120, 0))
    button_rect.setFill("lightgray")
    button_rect.draw(win)
    
    button_label = Text(Point(-150, -15), "Graph")
    button_label.setStyle("bold")
    button_label.draw(win)
    
    # Call the click-handling function
    wait_for_click_and_draw(win, steps_box, button_rect, button_label)
    
    # Close the window and exit
    win.close()

if __name__ == "__main__":
    main()