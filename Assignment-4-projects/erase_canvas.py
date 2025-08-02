import tkinter

CANVAS_WIDTH = 600
CANVAS_HEIGHT = 400
CELL_SIZE = 20
ERASER_SIZE = 50
COLOR_CELL = 'blue'
COLOR_ERASED = 'white'
COLOR_ERASER = 'gray'

def main():
    window = tkinter.Tk()
    window.title("Canvas Eraser")
    canvas = tkinter.Canvas(window, width=CANVAS_WIDTH, height=CANVAS_HEIGHT, bg='lightgray')
    canvas.pack()
    num_cols = CANVAS_WIDTH // CELL_SIZE
    num_rows = CANVAS_HEIGHT // CELL_SIZE
    for row in range(num_rows):
        for col in range(num_cols):
            x1 = col * CELL_SIZE
            y1 = row * CELL_SIZE
            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE
            canvas.create_rectangle(x1, y1, x2, y2, fill=COLOR_CELL, outline='black')

    eraser_x = (CANVAS_WIDTH - ERASER_SIZE) / 2
    eraser_y = (CANVAS_HEIGHT - ERASER_SIZE) / 2
    eraser = canvas.create_rectangle(
        eraser_x, eraser_y,
        eraser_x + ERASER_SIZE, eraser_y + ERASER_SIZE,
        fill=COLOR_ERASER,
        outline='red'  
    )
    drag_data = {"x": 0, "y": 0}

    def start_drag(event):
        drag_data["x"] = event.x
        drag_data["y"] = event.y

    def drag(event):
        dx = event.x - drag_data["x"]
        dy = event.y - drag_data["y"]
        canvas.move(eraser, dx, dy)
        drag_data["x"] = event.x
        drag_data["y"] = event.y
        
        eraser_coords = canvas.coords(eraser)
        overlapping_items = canvas.find_overlapping(*eraser_coords)
        for item_id in overlapping_items:
            if item_id != eraser:
                canvas.itemconfig(item_id, fill=COLOR_ERASED)

    canvas.bind("<Button-1>", start_drag)
    canvas.bind("<B1-Motion>", drag)

    window.mainloop()

if __name__ == '__main__':
    main()