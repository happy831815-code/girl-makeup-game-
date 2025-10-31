

# import tkinter as tk
# from tkinter import filedialog, colorchooser, ttk, messagebox
# from PIL import Image, ImageTk, ImageDraw, ImageOps
# import os
# import io

# ASSETS_DIR = "assets"
# BASE_FACE = os.path.join(ASSETS_DIR, "face.png")
# STICKERS = [os.path.join(ASSETS_DIR, "sticker1.png"),
#             os.path.join(ASSETS_DIR, "sticker2.png"),
#             os.path.join(ASSETS_DIR, "sticker3.png")]

# class MakeupGame(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Girls Makeup Game")
#         self.geometry("1000x700")
#         self.resizable(False, False)

#         # Canvas state
#         self.canvas_width = 700
#         self.canvas_height = 650

#         # Load base face image (if not found, create a simple placeholder)
#         self.base_image = self.load_base_face()
#         self.composite = self.base_image.copy()  # PIL image where we paint
#         self.draw = ImageDraw.Draw(self.composite)

#         # Keep history for undo
#         self.history = [self.composite.copy()]

#         # TK widgets
#         self.setup_ui()
#         self.redraw_canvas()

#         # Drawing state
#         self.tool = tk.StringVar(value="lipstick")  # lipstick | eyeshadow | brush
#         self.brush_size = tk.IntVar(value=12)
#         self.color = "#e91e63"  # default lipstick
#         self.current_sticker = None
#         self.drag_data = {"item": None, "x": 0, "y": 0}

#     def load_base_face(self):
#         if os.path.exists(BASE_FACE):
#             im = Image.open(BASE_FACE).convert("RGBA")
#             im = ImageOps.contain(im, (self.canvas_width, self.canvas_height))
#             # Create RGBA canvas same size
#             canvas_img = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255,255,255,0))
#             # center base face
#             x = (self.canvas_width - im.width) // 2
#             y = (self.canvas_height - im.height) // 2
#             canvas_img.paste(im, (x,y), im)
#             return canvas_img
#         else:
#             # placeholder: a simple face drawn with PIL
#             img = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255,255,255,255))
#             d = ImageDraw.Draw(img)
#             # head
#             d.ellipse([(150,80),(550,520)], fill=(255,224,189,255), outline=(0,0,0))
#             # eyes
#             d.ellipse([(260,230),(310,280)], fill=(255,255,255), outline=(0,0,0))
#             d.ellipse([(390,230),(440,280)], fill=(255,255,255), outline=(0,0,0))
#             d.ellipse([(285,255),(300,270)], fill=(0,0,0))
#             d.ellipse([(415,255),(430,270)], fill=(0,0,0))
#             # mouth
#             d.arc([(300,360),(400,420)], 0, 180, fill=(150,0,0), width=4)
#             return img

#     def setup_ui(self):
#         # Left: canvas
#         left = tk.Frame(self)
#         left.pack(side=tk.LEFT, padx=10, pady=10)

#         self.canvas = tk.Canvas(left, width=self.canvas_width, height=self.canvas_height, bg="#fff")
#         self.canvas.pack()
#         self.canvas_image_id = None

#         # Bind mouse events
#         self.canvas.bind("<B1-Motion>", self.on_paint)
#         self.canvas.bind("<ButtonRelease-1>", self.on_release)

#         # Right: controls
#         right = tk.Frame(self, width=280)
#         right.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

#         ttk.Label(right, text="Tools", font=(None, 12, 'bold')).pack(anchor=tk.W, pady=(0,6))
#         tools = [("Lipstick", "lipstick"), ("Eyeshadow", "eyeshadow"), ("Brush (blush)", "brush")]
#         for tname, tval in tools:
#             ttk.Radiobutton(right, text=tname, variable=self.tool, value=tval).pack(anchor=tk.W)

#         ttk.Label(right, text="Brush size").pack(anchor=tk.W, pady=(10,0))
#         ttk.Scale(right, from_=2, to=60, variable=self.brush_size, orient=tk.HORIZONTAL).pack(fill=tk.X)

#         ttk.Button(right, text="Choose Color", command=self.choose_color).pack(fill=tk.X, pady=(8,0))
#         ttk.Button(right, text="Undo", command=self.undo).pack(fill=tk.X, pady=(8,0))
#         ttk.Button(right, text="Save Makeup", command=self.save_image).pack(fill=tk.X, pady=(8,0))

#         ttk.Separator(right, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=12)
#         ttk.Label(right, text="Stickers", font=(None, 12, 'bold')).pack(anchor=tk.W)

#         # Sticker thumbnails
#         self.sticker_thumbs = []
#         sticker_frame = tk.Frame(right)
#         sticker_frame.pack(fill=tk.X)
#         for path in STICKERS:
#             if os.path.exists(path):
#                 im = Image.open(path).convert("RGBA")
#                 im.thumbnail((60,60), Image.ANTIALIAS)
#                 tkim = ImageTk.PhotoImage(im)
#                 btn = tk.Button(sticker_frame, image=tkim, command=lambda p=path: self.add_sticker(p))
#                 btn.image = tkim
#                 btn.pack(side=tk.LEFT, padx=4, pady=6)
#             else:
#                 lbl = tk.Label(sticker_frame, text="No Sticker")
#                 lbl.pack(side=tk.LEFT, padx=4, pady=6)

#         ttk.Separator(right, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=12)
#         ttk.Label(right, text="Extras", font=(None, 12, 'bold')).pack(anchor=tk.W)
#         ttk.Button(right, text="Load Face Image", command=self.load_face_image).pack(fill=tk.X, pady=(8,0))
#         ttk.Button(right, text="Clear Makeup", command=self.clear_makeup).pack(fill=tk.X, pady=(8,0))

#     def redraw_canvas(self):
#         # Convert composite PIL image to Tk image and draw
#         self.tk_image = ImageTk.PhotoImage(self.composite)
#         if self.canvas_image_id is None:
#             self.canvas_image_id = self.canvas.create_image(0,0, anchor=tk.NW, image=self.tk_image)
#         else:
#             self.canvas.itemconfig(self.canvas_image_id, image=self.tk_image)

#         # Make sure stickers (tk items) sit on top
#         # (we manage stickers as separate canvas images)

#     def on_paint(self, event):
#         x, y = event.x, event.y
#         size = self.brush_size.get()
#         tool = self.tool.get()
#         color = self.color
#         if tool in ("lipstick", "eyeshadow", "brush"):
#             # draw on composite
#             bbox = [x-size, y-size, x+size, y+size]
#             alpha = 160 if tool == "lipstick" else 120
#             if tool == "brush":
#                 color_rgba = self.hex_to_rgba(color, 80)
#             elif tool == "eyeshadow":
#                 color_rgba = self.hex_to_rgba(color, 150)
#             else:
#                 color_rgba = self.hex_to_rgba(color, 200)
#             # Draw an ellipse (soft round brush)
#             brush_im = Image.new("RGBA", (size*2, size*2), (255,255,255,0))
#             bd = ImageDraw.Draw(brush_im)
#             bd.ellipse([(0,0),(2*size,2*size)], fill=color_rgba)
#             self.composite.paste(brush_im, (x-size, y-size), brush_im)
#             self.history.append(self.composite.copy())
#             # To keep history reasonable, cap it
#             if len(self.history) > 30:
#                 self.history.pop(0)
#             self.redraw_canvas()
#         # If dragging sticker, that logic handled separately

#     def on_release(self, event):
#         # finalize stroke
#         pass

#     def hex_to_rgba(self, h, a=200):
#         h = h.lstrip('#')
#         lv = len(h)
#         return tuple(int(h[i:i+lv//3], 16) for i in range(0, lv, lv//3)) + (a,)

#     def choose_color(self):
#         c = colorchooser.askcolor(color=self.color, title="Choose Color")
#         if c and c[1]:
#             self.color = c[1]

#     def undo(self):
#         if len(self.history) > 1:
#             self.history.pop()  # remove current
#             self.composite = self.history[-1].copy()
#             self.draw = ImageDraw.Draw(self.composite)
#             self.redraw_canvas()
#         else:
#             messagebox.showinfo("Undo", "Nothing to undo")

#     def save_image(self):
#         # Save composite to file (PNG)
#         path = filedialog.asksaveasfilename(defaultextension=".png",
#                                             filetypes=[("PNG Image","*.png")],
#                                             title="Save makeup as...")
#         if not path:
#             return
#         # If the canvas has stickers as separate canvas items, merge them
#         final = self.composite.copy()
#         # Find all canvas images (stickers) and paste them onto final
#         for item in self.canvas.find_all():
#             if item == self.canvas_image_id:
#                 continue
#             # We embedded sticker image objects on canvas with tag data
#             tag = self.canvas.gettags(item)
#             # sticker items we create will have tag 'sticker'
#             if 'sticker' in tag:
#                 coords = self.canvas.coords(item)
#                 x, y = int(coords[0]), int(coords[1])
#                 tkimg = self.canvas.itemcget(item, 'image')
#                 # retrieve actual PIL from the stored reference
#                 pil = getattr(self.canvas, 'pil_for_' + str(item), None)
#                 if pil:
#                     # pil's anchor is center; convert to top-left
#                     w,h = pil.size
#                     final.paste(pil, (x - w//2, y - h//2), pil)
#         final.save(path)
#         messagebox.showinfo("Saved", f"Makeup saved to {path}")

#     def add_sticker(self, path):
#         if not os.path.exists(path):
#             messagebox.showerror("Sticker missing", f"Sticker file not found:\n{path}")
#             return
#         im = Image.open(path).convert("RGBA")
#         # default sticker size
#         im.thumbnail((200,200), Image.ANTIALIAS)
#         tkim = ImageTk.PhotoImage(im)
#         # place in center
#         x = self.canvas_width // 2
#         y = self.canvas_height // 2
#         item = self.canvas.create_image(x, y, image=tkim)
#         # Save reference to Tk image to avoid GC
#         setattr(self.canvas, 'img_for_' + str(item), tkim)
#         # Save PIL for merging on save
#         setattr(self.canvas, 'pil_for_' + str(item), im)
#         # Tag as sticker
#         self.canvas.addtag_withtag('sticker', item)
#         # Bind drag
#         self.canvas.tag_bind(item, '<ButtonPress-1>', lambda e, it=item: self.start_drag(it, e))
#         self.canvas.tag_bind(item, '<B1-Motion>', lambda e, it=item: self.do_drag(it, e))
#         self.canvas.tag_bind(item, '<ButtonRelease-1>', lambda e, it=item: self.end_drag(it, e))
#         # Context menu for resize/delete
#         self.canvas.tag_bind(item, '<Button-3>', lambda e, it=item: self.show_sticker_menu(it, e))

#     def start_drag(self, item, event):
#         # record drag start
#         self.drag_data['item'] = item
#         self.drag_data['x'] = event.x
#         self.drag_data['y'] = event.y

#     def do_drag(self, item, event):
#         dx = event.x - self.drag_data['x']
#         dy = event.y - self.drag_data['y']
#         self.canvas.move(item, dx, dy)
#         self.drag_data['x'] = event.x
#         self.drag_data['y'] = event.y

#     def end_drag(self, item, event):
#         self.drag_data['item'] = None

#     def show_sticker_menu(self, item, event):
#         menu = tk.Menu(self, tearoff=0)
#         menu.add_command(label="Resize +", command=lambda: self.resize_sticker(item, 1.2))
#         menu.add_command(label="Resize -", command=lambda: self.resize_sticker(item, 0.8))
#         menu.add_separator()
#         menu.add_command(label="Remove", command=lambda: self.remove_sticker(item))
#         menu.tk_popup(event.x_root, event.y_root)

#     def resize_sticker(self, item, scale):
#         pil = getattr(self.canvas, 'pil_for_' + str(item), None)
#         if not pil:
#             return
#         nw = int(pil.width * scale)
#         nh = int(pil.height * scale)
#         if nw < 10 or nh < 10 or nw > 1000:
#             return
#         pil2 = pil.resize((nw, nh), Image.ANTIALIAS)
#         tkim = ImageTk.PhotoImage(pil2)
#         setattr(self.canvas, 'img_for_' + str(item), tkim)
#         setattr(self.canvas, 'pil_for_' + str(item), pil2)
#         self.canvas.itemconfig(item, image=tkim)

#     def remove_sticker(self, item):
#         self.canvas.delete(item)
#         try:
#             delattr(self.canvas, 'img_for_' + str(item))
#             delattr(self.canvas, 'pil_for_' + str(item))
#         except Exception:
#             pass

#     def load_face_image(self):
#         path = filedialog.askopenfilename(title="Select face/base image",
#                                           filetypes=[("PNG/JPG","*.png;*.jpg;*.jpeg")])
#         if not path:
#             return
#         im = Image.open(path).convert("RGBA")
#         im = ImageOps.contain(im, (self.canvas_width, self.canvas_height))
#         canvas_img = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255,255,255,0))
#         x = (self.canvas_width - im.width) // 2
#         y = (self.canvas_height - im.height) // 2
#         canvas_img.paste(im, (x,y), im)
#         self.composite = canvas_img
#         self.history.append(self.composite.copy())
#         self.redraw_canvas()

#     def clear_makeup(self):
#         # reset to base face
#         self.composite = self.base_image.copy()
#         self.history.append(self.composite.copy())
#         # clear stickers
#         for item in list(self.canvas.find_all()):
#             if item != self.canvas_image_id:
#                 self.canvas.delete(item)
#         self.redraw_canvas()

# if __name__ == '__main__':
#     app = MakeupGame()
#     app.mainloop()









import tkinter as tk
from tkinter import filedialog, colorchooser, ttk, messagebox
from PIL import Image, ImageTk, ImageDraw, ImageOps
import os
import io

ASSETS_DIR = "assets"
BASE_FACE = os.path.join(ASSETS_DIR, "glasses.png")
STICKERS = [os.path.join(ASSETS_DIR, "glasses.png"),
            os.path.join(ASSETS_DIR, "glasses.png"),
            os.path.join(ASSETS_DIR, "glasses.png")]

class MakeupGame(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Girls Makeup Game")
        self.geometry("1000x700")
        self.resizable(False, False)

        # Canvas state
        self.canvas_width = 700
        self.canvas_height = 650

        # Load base face image (if not found, create a simple placeholder)
        self.base_image = self.load_base_face()
        self.composite = self.base_image.copy()  # PIL image where we paint
        self.draw = ImageDraw.Draw(self.composite)

        # Keep history for undo
        self.history = [self.composite.copy()]

        # --- Initialize drawing state BEFORE setup_ui() ---
        self.tool = tk.StringVar(value="lipstick")  # lipstick | eyeshadow | brush
        self.brush_size = tk.IntVar(value=12)
        self.color = "#e91e63"  # default lipstick
        self.current_sticker = None
        self.drag_data = {"item": None, "x": 0, "y": 0}

        # TK widgets
        self.setup_ui()
        self.redraw_canvas()

    def load_base_face(self):
        if os.path.exists(BASE_FACE):
            im = Image.open(BASE_FACE).convert("RGBA")
            im = ImageOps.contain(im, (self.canvas_width, self.canvas_height))
            # Create RGBA canvas same size
            canvas_img = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255,255,255,0))
            # center base face
            x = (self.canvas_width - im.width) // 2
            y = (self.canvas_height - im.height) // 2
            canvas_img.paste(im, (x,y), im)
            return canvas_img
        else:
            # placeholder: a simple face drawn with PIL
            img = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255,255,255,255))
            d = ImageDraw.Draw(img)
            # head
            d.ellipse([(150,80),(550,520)], fill=(255,224,189,255), outline=(0,0,0))
            # eyes
            d.ellipse([(260,230),(310,280)], fill=(255,255,255), outline=(0,0,0))
            d.ellipse([(390,230),(440,280)], fill=(255,255,255), outline=(0,0,0))
            d.ellipse([(285,255),(300,270)], fill=(0,0,0))
            d.ellipse([(415,255),(430,270)], fill=(0,0,0))
            # mouth
            d.arc([(300,360),(400,420)], 0, 180, fill=(150,0,0), width=4)
            return img

    def setup_ui(self):
        # Left: canvas
        left = tk.Frame(self)
        left.pack(side=tk.LEFT, padx=10, pady=10)

        self.canvas = tk.Canvas(left, width=self.canvas_width, height=self.canvas_height, bg="#fff")
        self.canvas.pack()
        self.canvas_image_id = None

        # Bind mouse events
        self.canvas.bind("<B1-Motion>", self.on_paint)
        self.canvas.bind("<ButtonRelease-1>", self.on_release)

        # Right: controls
        right = tk.Frame(self, width=280)
        right.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

        ttk.Label(right, text="Tools", font=(None, 12, 'bold')).pack(anchor=tk.W, pady=(0,6))
        tools = [("Lipstick", "lipstick"), ("Eyeshadow", "eyeshadow"), ("Brush (blush)", "brush")]
        for tname, tval in tools:
            ttk.Radiobutton(right, text=tname, variable=self.tool, value=tval).pack(anchor=tk.W)

        ttk.Label(right, text="Brush size").pack(anchor=tk.W, pady=(10,0))
        ttk.Scale(right, from_=2, to=60, variable=self.brush_size, orient=tk.HORIZONTAL).pack(fill=tk.X)

        ttk.Button(right, text="Choose Color", command=self.choose_color).pack(fill=tk.X, pady=(8,0))
        ttk.Button(right, text="Undo", command=self.undo).pack(fill=tk.X, pady=(8,0))
        ttk.Button(right, text="Save Makeup", command=self.save_image).pack(fill=tk.X, pady=(8,0))

        ttk.Separator(right, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=12)
        ttk.Label(right, text="Stickers", font=(None, 12, 'bold')).pack(anchor=tk.W)

        # Sticker thumbnails
        self.sticker_thumbs = []
        sticker_frame = tk.Frame(right)
        sticker_frame.pack(fill=tk.X)
        for path in STICKERS:
            if os.path.exists(path):
                im = Image.open(path).convert("RGBA")
                im.thumbnail((60,60), Image.LANCZOS)
                tkim = ImageTk.PhotoImage(im)
                btn = tk.Button(sticker_frame, image=tkim, command=lambda p=path: self.add_sticker(p))
                btn.image = tkim
                btn.pack(side=tk.LEFT, padx=4, pady=6)
            else:
                lbl = tk.Label(sticker_frame, text="No Sticker")
                lbl.pack(side=tk.LEFT, padx=4, pady=6)

        ttk.Separator(right, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=12)
        ttk.Label(right, text="Extras", font=(None, 12, 'bold')).pack(anchor=tk.W)
        ttk.Button(right, text="Load Face Image", command=self.load_face_image).pack(fill=tk.X, pady=(8,0))
        ttk.Button(right, text="Clear Makeup", command=self.clear_makeup).pack(fill=tk.X, pady=(8,0))

    def redraw_canvas(self):
        # Convert composite PIL image to Tk image and draw
        self.tk_image = ImageTk.PhotoImage(self.composite)
        if self.canvas_image_id is None:
            self.canvas_image_id = self.canvas.create_image(0,0, anchor=tk.NW, image=self.tk_image)
        else:
            self.canvas.itemconfig(self.canvas_image_id, image=self.tk_image)

    def on_paint(self, event):
        x, y = event.x, event.y
        size = self.brush_size.get()
        tool = self.tool.get()
        color = self.color
        if tool in ("lipstick", "eyeshadow", "brush"):
            # draw on composite
            alpha = 160 if tool == "lipstick" else 120
            if tool == "brush":
                color_rgba = self.hex_to_rgba(color, 80)
            elif tool == "eyeshadow":
                color_rgba = self.hex_to_rgba(color, 150)
            else:
                color_rgba = self.hex_to_rgba(color, 200)
            # Draw an ellipse (soft round brush)
            brush_im = Image.new("RGBA", (size*2, size*2), (255,255,255,0))
            bd = ImageDraw.Draw(brush_im)
            bd.ellipse([(0,0),(2*size,2*size)], fill=color_rgba)
            self.composite.paste(brush_im, (x-size, y-size), brush_im)
            self.history.append(self.composite.copy())
            if len(self.history) > 30:
                self.history.pop(0)
            self.redraw_canvas()

    def on_release(self, event):
        pass

    def hex_to_rgba(self, h, a=200):
        h = h.lstrip('#')
        lv = len(h)
        return tuple(int(h[i:i+lv//3], 16) for i in range(0, lv, lv//3)) + (a,)

    def choose_color(self):
        c = colorchooser.askcolor(color=self.color, title="Choose Color")
        if c and c[1]:
            self.color = c[1]

    def undo(self):
        if len(self.history) > 1:
            self.history.pop()
            self.composite = self.history[-1].copy()
            self.draw = ImageDraw.Draw(self.composite)
            self.redraw_canvas()
        else:
            messagebox.showinfo("Undo", "Nothing to undo")

    def save_image(self):
        path = filedialog.asksaveasfilename(defaultextension=".png",
                                            filetypes=[("PNG Image","*.png")],
                                            title="Save makeup as...")
        if not path:
            return
        final = self.composite.copy()
        for item in self.canvas.find_all():
            if item == self.canvas_image_id:
                continue
            tag = self.canvas.gettags(item)
            if 'sticker' in tag:
                coords = self.canvas.coords(item)
                x, y = int(coords[0]), int(coords[1])
                pil = getattr(self.canvas, 'pil_for_' + str(item), None)
                if pil:
                    w,h = pil.size
                    final.paste(pil, (x - w//2, y - h//2), pil)
        final.save(path)
        messagebox.showinfo("Saved", f"Makeup saved to {path}")

    def add_sticker(self, path):
        if not os.path.exists(path):
            messagebox.showerror("Sticker missing", f"Sticker file not found:\n{path}")
            return
        im = Image.open(path).convert("RGBA")
        im.thumbnail((200,200), Image.LANCZOS)
        tkim = ImageTk.PhotoImage(im)
        x = self.canvas_width // 2
        y = self.canvas_height // 2
        item = self.canvas.create_image(x, y, image=tkim)
        setattr(self.canvas, 'img_for_' + str(item), tkim)
        setattr(self.canvas, 'pil_for_' + str(item), im)
        self.canvas.addtag_withtag('sticker', item)
        self.canvas.tag_bind(item, '<ButtonPress-1>', lambda e, it=item: self.start_drag(it, e))
        self.canvas.tag_bind(item, '<B1-Motion>', lambda e, it=item: self.do_drag(it, e))
        self.canvas.tag_bind(item, '<ButtonRelease-1>', lambda e, it=item: self.end_drag(it, e))
        self.canvas.tag_bind(item, '<Button-3>', lambda e, it=item: self.show_sticker_menu(it, e))

    def start_drag(self, item, event):
        self.drag_data['item'] = item
        self.drag_data['x'] = event.x
        self.drag_data['y'] = event.y

    def do_drag(self, item, event):
        dx = event.x - self.drag_data['x']
        dy = event.y - self.drag_data['y']
        self.canvas.move(item, dx, dy)
        self.drag_data['x'] = event.x
        self.drag_data['y'] = event.y

    def end_drag(self, item, event):
        self.drag_data['item'] = None

    def show_sticker_menu(self, item, event):
        menu = tk.Menu(self, tearoff=0)
        menu.add_command(label="Resize +", command=lambda: self.resize_sticker(item, 1.2))
        menu.add_command(label="Resize -", command=lambda: self.resize_sticker(item, 0.8))
        menu.add_separator()
        menu.add_command(label="Remove", command=lambda: self.remove_sticker(item))
        menu.tk_popup(event.x_root, event.y_root)

    def resize_sticker(self, item, scale):
        pil = getattr(self.canvas, 'pil_for_' + str(item), None)
        if not pil:
            return
        nw = int(pil.width * scale)
        nh = int(pil.height * scale)
        if nw < 10 or nh < 10 or nw > 1000:
            return
        pil2 = pil.resize((nw, nh), Image.LANCZOS)
        tkim = ImageTk.PhotoImage(pil2)
        setattr(self.canvas, 'img_for_' + str(item), tkim)
        setattr(self.canvas, 'pil_for_' + str(item), pil2)
        self.canvas.itemconfig(item, image=tkim)

    def remove_sticker(self, item):
        self.canvas.delete(item)
        try:
            delattr(self.canvas, 'img_for_' + str(item))
            delattr(self.canvas, 'pil_for_' + str(item))
        except Exception:
            pass

    def load_face_image(self):
        path = filedialog.askopenfilename(title="Select face/base image",
                                          filetypes=[("PNG/JPG","*.png;*.jpg;*.jpeg")])
        if not path:
            return
        im = Image.open(path).convert("RGBA")
        im = ImageOps.contain(im, (self.canvas_width, self.canvas_height))
        canvas_img = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255,255,255,0))
        x = (self.canvas_width - im.width) // 2
        y = (self.canvas_height - im.height) // 2
        canvas_img.paste(im, (x,y), im)
        self.composite = canvas_img
        self.history.append(self.composite.copy())
        self.redraw_canvas()

    def clear_makeup(self):
        self.composite = self.base_image.copy()
        self.history.append(self.composite.copy())
        for item in list(self.canvas.find_all()):
            if item != self.canvas_image_id:
                self.canvas.delete(item)
        self.redraw_canvas()

if __name__ == '__main__':
    app = MakeupGame()
    app.mainloop()









# import tkinter as tk
# from tkinter import filedialog, colorchooser, ttk, messagebox
# from PIL import Image, ImageTk, ImageDraw, ImageOps
# import os

# # ✅ Absolute path to your image folder
# BASE_FACE = r"face.png"   # <-- Change 'face.png' to your image filename if different

# # Example stickers (optional, can replace with your own PNGs)
# STICKERS = [
#     r"D:\makeup gamepy\img\glasses.png",
#     r"D:\makeup gamepy\img\glasses.png",
#     r"D:\makeup gamepy\img\glasses.png"
# ]

# class MakeupGame(tk.Tk):
#     def __init__(self):
#         super().__init__()
#         self.title("Girls Makeup Game")
#         self.geometry("1000x700")
#         self.resizable(False, False)

#         # Canvas settings
#         self.canvas_width = 700
#         self.canvas_height = 650

#         # Load base face image
#         self.base_image = self.load_base_face()
#         self.composite = self.base_image.copy()
#         self.draw = ImageDraw.Draw(self.composite)

#         # Undo history
#         self.history = [self.composite.copy()]

#         # Default tool settings
#         self.tool = tk.StringVar(value="lipstick")
#         self.brush_size = tk.IntVar(value=12)
#         self.color = "#e91e63"
#         self.current_sticker = None
#         self.drag_data = {"item": None, "x": 0, "y": 0}

#         self.setup_ui()
#         self.redraw_canvas()

#     def load_base_face(self):
#         """Load the face image or draw a placeholder."""
#         if os.path.exists(BASE_FACE):
#             im = Image.open(BASE_FACE).convert("RGBA")
#             im = ImageOps.contain(im, (self.canvas_width, self.canvas_height))
#             canvas_img = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255, 255, 255, 0))
#             x = (self.canvas_width - im.width) // 2
#             y = (self.canvas_height - im.height) // 2
#             canvas_img.paste(im, (x, y), im)
#             return canvas_img
#         else:
#             # fallback if missing
#             img = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255, 255, 255, 255))
#             d = ImageDraw.Draw(img)
#             d.text((250, 300), "Base image not found", fill="red")
#             return img

#     def setup_ui(self):
#         left = tk.Frame(self)
#         left.pack(side=tk.LEFT, padx=10, pady=10)

#         self.canvas = tk.Canvas(left, width=self.canvas_width, height=self.canvas_height, bg="#fff")
#         self.canvas.pack()
#         self.canvas_image_id = None

#         self.canvas.bind("<B1-Motion>", self.on_paint)
#         self.canvas.bind("<ButtonRelease-1>", self.on_release)

#         right = tk.Frame(self, width=280)
#         right.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

#         ttk.Label(right, text="Tools", font=(None, 12, 'bold')).pack(anchor=tk.W, pady=(0, 6))
#         tools = [("Lipstick", "lipstick"), ("Eyeshadow", "eyeshadow"), ("Brush (blush)", "brush")]
#         for tname, tval in tools:
#             ttk.Radiobutton(right, text=tname, variable=self.tool, value=tval).pack(anchor=tk.W)

#         ttk.Label(right, text="Brush size").pack(anchor=tk.W, pady=(10, 0))
#         ttk.Scale(right, from_=2, to=60, variable=self.brush_size, orient=tk.HORIZONTAL).pack(fill=tk.X)

#         ttk.Button(right, text="Choose Color", command=self.choose_color).pack(fill=tk.X, pady=(8, 0))
#         ttk.Button(right, text="Undo", command=self.undo).pack(fill=tk.X, pady=(8, 0))
#         ttk.Button(right, text="Save Makeup", command=self.save_image).pack(fill=tk.X, pady=(8, 0))

#         ttk.Separator(right, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=12)
#         ttk.Label(right, text="Stickers", font=(None, 12, 'bold')).pack(anchor=tk.W)

#         sticker_frame = tk.Frame(right)
#         sticker_frame.pack(fill=tk.X)
#         for path in STICKERS:
#             if os.path.exists(path):
#                 im = Image.open(path).convert("RGBA")
#                 im.thumbnail((60, 60), Image.LANCZOS)
#                 tkim = ImageTk.PhotoImage(im)
#                 btn = tk.Button(sticker_frame, image=tkim, command=lambda p=path: self.add_sticker(p))
#                 btn.image = tkim
#                 btn.pack(side=tk.LEFT, padx=4, pady=6)
#             else:
#                 lbl = tk.Label(sticker_frame, text="No Sticker")
#                 lbl.pack(side=tk.LEFT, padx=4, pady=6)

#         ttk.Separator(right, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=12)
#         ttk.Label(right, text="Extras", font=(None, 12, 'bold')).pack(anchor=tk.W)
#         ttk.Button(right, text="Load Face Image", command=self.load_face_image).pack(fill=tk.X, pady=(8, 0))
#         ttk.Button(right, text="Clear Makeup", command=self.clear_makeup).pack(fill=tk.X, pady=(8, 0))

#     def redraw_canvas(self):
#         self.tk_image = ImageTk.PhotoImage(self.composite)
#         if self.canvas_image_id is None:
#             self.canvas_image_id = self.canvas.create_image(0, 0, anchor=tk.NW, image=self.tk_image)
#         else:
#             self.canvas.itemconfig(self.canvas_image_id, image=self.tk_image)

#     def on_paint(self, event):
#         x, y = event.x, event.y
#         size = self.brush_size.get()
#         tool = self.tool.get()
#         color = self.color

#         if tool in ("lipstick", "eyeshadow", "brush"):
#             if tool == "brush":
#                 color_rgba = self.hex_to_rgba(color, 80)
#             elif tool == "eyeshadow":
#                 color_rgba = self.hex_to_rgba(color, 150)
#             else:
#                 color_rgba = self.hex_to_rgba(color, 200)

#             brush_im = Image.new("RGBA", (size * 2, size * 2), (255, 255, 255, 0))
#             bd = ImageDraw.Draw(brush_im)
#             bd.ellipse([(0, 0), (2 * size, 2 * size)], fill=color_rgba)
#             self.composite.paste(brush_im, (x - size, y - size), brush_im)
#             self.history.append(self.composite.copy())
#             if len(self.history) > 30:
#                 self.history.pop(0)
#             self.redraw_canvas()

#     def on_release(self, event):
#         pass

#     def hex_to_rgba(self, h, a=200):
#         h = h.lstrip('#')
#         lv = len(h)
#         return tuple(int(h[i:i + lv // 3], 16) for i in range(0, lv, lv // 3)) + (a,)

#     def choose_color(self):
#         c = colorchooser.askcolor(color=self.color, title="Choose Color")
#         if c and c[1]:
#             self.color = c[1]

#     def undo(self):
#         if len(self.history) > 1:
#             self.history.pop()
#             self.composite = self.history[-1].copy()
#             self.draw = ImageDraw.Draw(self.composite)
#             self.redraw_canvas()
#         else:
#             messagebox.showinfo("Undo", "Nothing to undo")

#     def save_image(self):
#         path = filedialog.asksaveasfilename(defaultextension=".png",
#                                             filetypes=[("PNG Image", "*.png")],
#                                             title="Save makeup as...")
#         if not path:
#             return
#         final = self.composite.copy()
#         for item in self.canvas.find_all():
#             if item == self.canvas_image_id:
#                 continue
#             tag = self.canvas.gettags(item)
#             if 'sticker' in tag:
#                 coords = self.canvas.coords(item)
#                 x, y = int(coords[0]), int(coords[1])
#                 pil = getattr(self.canvas, 'pil_for_' + str(item), None)
#                 if pil:
#                     w, h = pil.size
#                     final.paste(pil, (x - w // 2, y - h // 2), pil)
#         final.save(path)
#         messagebox.showinfo("Saved", f"Makeup saved to {path}")

#     def add_sticker(self, path):
#         if not os.path.exists(path):
#             messagebox.showerror("Sticker missing", f"Sticker file not found:\n{path}")
#             return
#         im = Image.open(path).convert("RGBA")
#         im.thumbnail((200, 200), Image.LANCZOS)
#         tkim = ImageTk.PhotoImage(im)
#         x = self.canvas_width // 2
#         y = self.canvas_height // 2
#         item = self.canvas.create_image(x, y, image=tkim)
#         setattr(self.canvas, 'img_for_' + str(item), tkim)
#         setattr(self.canvas, 'pil_for_' + str(item), im)
#         self.canvas.addtag_withtag('sticker', item)
#         self.canvas.tag_bind(item, '<ButtonPress-1>', lambda e, it=item: self.start_drag(it, e))
#         self.canvas.tag_bind(item, '<B1-Motion>', lambda e, it=item: self.do_drag(it, e))
#         self.canvas.tag_bind(item, '<ButtonRelease-1>', lambda e, it=item: self.end_drag(it, e))
#         self.canvas.tag_bind(item, '<Button-3>', lambda e, it=item: self.show_sticker_menu(it, e))

#     def start_drag(self, item, event):
#         self.drag_data['item'] = item
#         self.drag_data['x'] = event.x
#         self.drag_data['y'] = event.y

#     def do_drag(self, item, event):
#         dx = event.x - self.drag_data['x']
#         dy = event.y - self.drag_data['y']
#         self.canvas.move(item, dx, dy)
#         self.drag_data['x'] = event.x
#         self.drag_data['y'] = event.y

#     def end_drag(self, item, event):
#         self.drag_data['item'] = None

#     def show_sticker_menu(self, item, event):
#         menu = tk.Menu(self, tearoff=0)
#         menu.add_command(label="Resize +", command=lambda: self.resize_sticker(item, 1.2))
#         menu.add_command(label="Resize -", command=lambda: self.resize_sticker(item, 0.8))
#         menu.add_separator()
#         menu.add_command(label="Remove", command=lambda: self.remove_sticker(item))
#         menu.tk_popup(event.x_root, event.y_root)

#     def resize_sticker(self, item, scale):
#         pil = getattr(self.canvas, 'pil_for_' + str(item), None)
#         if not pil:
#             return
#         nw = int(pil.width * scale)
#         nh = int(pil.height * scale)
#         if nw < 10 or nh < 10 or nw > 1000:
#             return
#         pil2 = pil.resize((nw, nh), Image.LANCZOS)
#         tkim = ImageTk.PhotoImage(pil2)
#         setattr(self.canvas, 'img_for_' + str(item), tkim)
#         setattr(self.canvas, 'pil_for_' + str(item), pil2)
#         self.canvas.itemconfig(item, image=tkim)

#     def remove_sticker(self, item):
#         self.canvas.delete(item)
#         try:
#             delattr(self.canvas, 'img_for_' + str(item))
#             delattr(self.canvas, 'pil_for_' + str(item))
#         except Exception:
#             pass

#     def load_face_image(self):
#         path = filedialog.askopenfilename(title="Select face/base image",
#                                           filetypes=[("PNG/JPG", "*.png;*.jpg;*.jpeg")])
#         if not path:
#             return
#         im = Image.open(path).convert("RGBA")
#         im = ImageOps.contain(im, (self.canvas_width, self.canvas_height))
#         canvas_img = Image.new("RGBA", (self.canvas_width, self.canvas_height), (255, 255, 255, 0))
#         x = (self.canvas_width - im.width) // 2
#         y = (self.canvas_height - im.height) // 2
#         canvas_img.paste(im, (x, y), im)
#         self.composite = canvas_img
#         self.history.append(self.composite.copy())
#         self.redraw_canvas()

#     def clear_makeup(self):
#         self.composite = self.base_image.copy()
#         self.history.append(self.composite.copy())
#         for item in list(self.canvas.find_all()):
#             if item != self.canvas_image_id:
#                 self.canvas.delete(item)
#         self.redraw_canvas()

# if __name__ == '__main__':
#     app = MakeupGame()
#     app.mainloop()

