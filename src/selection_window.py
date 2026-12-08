import tkinter as tk


class SelectionWindow:
    """Full-screen freehand selector.

    Hold the left mouse button and draw around the text. Press Escape or
    right-click to cancel the selection.
    """

    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Select OCR area")
        self.root.attributes("-fullscreen", True)
        self.root.attributes("-alpha", 0.30)
        self.root.attributes("-topmost", True)
        self.root.configure(bg="black")
        self.root.config(cursor="crosshair")

        self.canvas = tk.Canvas(
            self.root,
            bg="black",
            highlightthickness=0,
            cursor="crosshair",
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.points = []
        self.drawing = False
        self.selection = None
        self.cancelled = False

        self.canvas.create_text(
            20, 20,
            anchor="nw",
            text="Hold LEFT mouse button and draw around the text. Release to scan.  |  ESC or RIGHT-CLICK = cancel",
            fill="white",
            font=("Segoe UI", 12, "bold"),
        )

        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)
        self.canvas.bind("<ButtonPress-3>", self.cancel)
        self.root.bind("<Escape>", self.cancel)
        self.root.protocol("WM_DELETE_WINDOW", self.cancel)
        self.root.focus_force()

    def on_press(self, event):
        self.drawing = True
        self.points = [(event.x_root, event.y_root)]
        self.canvas.delete("selection")

    def on_drag(self, event):
        if not self.drawing:
            return

        point = (event.x_root, event.y_root)
        if point == self.points[-1]:
            return

        previous = self.points[-1]
        self.points.append(point)
        self.canvas.create_line(
            previous[0] - self.root.winfo_rootx(),
            previous[1] - self.root.winfo_rooty(),
            event.x,
            event.y,
            fill="#00ff66",
            width=3,
            capstyle=tk.ROUND,
            joinstyle=tk.ROUND,
            tags="selection",
        )

    def on_release(self, event):
        if not self.drawing:
            return
        self.drawing = False

        final_point = (event.x_root, event.y_root)
        if final_point != self.points[-1]:
            self.points.append(final_point)

        # A polygon needs at least three distinct points.
        if len(set(self.points)) < 3:
            self.cancel()
            return

        xs = [point[0] for point in self.points]
        ys = [point[1] for point in self.points]
        left, top = min(xs), min(ys)
        right, bottom = max(xs), max(ys)

        if right <= left or bottom <= top:
            self.cancel()
            return

        self.selection = {
            "bbox": (left, top, right, bottom),
            "points": self.points[:],
        }
        self.root.destroy()

    def cancel(self, _event=None):
        self.cancelled = True
        self.selection = None
        try:
            self.root.destroy()
        except tk.TclError:
            pass

    def select(self):
        self.root.mainloop()
        return None if self.cancelled else self.selection

### Antony + 
class SelectionWindow_quadrilateral:
    """Full-screen freehand selector.

    Hold the left mouse button and draw around the text. Press Escape or
    right-click to cancel the selection.
    """

    def __init__(self):
        self.root = tk.Tk()

        self.root.attributes("-fullscreen", True)
        self.root.attributes("-alpha", 0.3)
        self.root.attributes("-topmost", True)

        self.root.configure(bg="black")
        self.root.config(cursor="crosshair")

        self.canvas = tk.Canvas(
            self.root,
            bg="black",
            highlightthickness=0
        )

        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.start_x = 0
        self.start_y = 0
        self.rect = None
        self.selection = None

        self.canvas.bind("<ButtonPress-1>", self.on_press)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

    def on_press(self, event):
        self.start_x = event.x_root
        self.start_y = event.y_root

        self.rect = self.canvas.create_rectangle(
            event.x,
            event.y,
            event.x,
            event.y,
            outline="red",
            width=2
        )

    def on_drag(self, event):
        self.canvas.coords(
            self.rect,
            self.start_x,
            self.start_y,
            event.x_root,
            event.y_root
        )

    def on_release(self, event):
        self.selection = (
            min(self.start_x, event.x_root),
            min(self.start_y, event.y_root),
            max(self.start_x, event.x_root),
            max(self.start_y, event.y_root)
        )

        self.root.destroy()

    def select(self):
        self.root.mainloop()
        return self.selection

###