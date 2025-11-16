import tkinter as tk 
from tkinter import filedialog, messagebox, simpledialog
from tkinter import ttk
from PIL import Image, ImageTk
import numpy as np
import cv2

class ImageEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Deskew and Scale Tool")
        
        self.canvas = tk.Canvas(root)
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.scroll_x = ttk.Scrollbar(root, orient=tk.HORIZONTAL, command=self.canvas.xview)
        self.scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.scroll_y = ttk.Scrollbar(root, orient=tk.VERTICAL, command=self.canvas.yview)
        self.scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.canvas.configure(xscrollcommand=self.scroll_x.set, yscrollcommand=self.scroll_y.set)
        self.canvas.bind("<Motion>", self.show_coordinates)
        self.canvas.bind("<Button-1>", self.click_event)
        
        # Bind zoom keys
        self.root.bind("<plus>", self.zoom_in)
        self.root.bind("<minus>", self.zoom_out)
        self.root.bind("=", self.zoom_in)   # Some keyboards use '=' for '+'
        self.root.bind("_", self.zoom_out)  # Some keyboards use '_' for '-'

        self.image = None
        self.tk_image = None
        self.points = []  # List to store points for perspective transform
        self.dpi = 300  # Default DPI value
        self.zoom_factor = 1.0  # Zoom level

        # Create a menu bar
        menubar = tk.Menu(root)
        root.config(menu=menubar)

        # Create a file menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)

        file_menu.add_command(label="Open", command=self.load_image)
        file_menu.add_command(label="Save", command=self.save_image)
        file_menu.add_command(label="Save As", command=self.save_as_image)

        # Create an edit menu
        edit_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Edit", menu=edit_menu)

        edit_menu.add_command(label="Deskew", command=self.prompt_deskew)
        edit_menu.add_command(label="Change DPI", command=self.adjust_dpi)
        edit_menu.add_command(label="Scale", command=self.scale_image)
        edit_menu.add_command(label="Mirror Vertical", command=self.mirror_vertical)
        edit_menu.add_command(label="Mirror Horizontal", command=self.mirror_horizontal)

    def load_image(self):
        file_path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png;*.jpg;*.jpeg;*.bmp;*.gif")])
        if file_path:
            self.image = cv2.cvtColor(cv2.imread(file_path), cv2.COLOR_BGR2RGB)
            self.zoom_factor = 1.0
            self.display_image()
    
    def display_image(self):
        if self.image is None:
            return
        # Apply zoom scaling
        h, w = self.image.shape[:2]
        new_w = int(w * self.zoom_factor)
        new_h = int(h * self.zoom_factor)
        resized = cv2.resize(self.image, (new_w, new_h), interpolation=cv2.INTER_CUBIC)

        self.tk_image = ImageTk.PhotoImage(Image.fromarray(resized))
        self.canvas.delete("all")  # clear previous image
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.tk_image)
        self.canvas.config(scrollregion=self.canvas.bbox(tk.ALL))
    
    def zoom_in(self, event=None):
        if self.image is not None:
            self.zoom_factor *= 1.1
            self.display_image()

    def zoom_out(self, event=None):
        if self.image is not None and self.zoom_factor > 0.2:
            self.zoom_factor /= 1.1
            self.display_image()
    
    def show_coordinates(self, event):
        if self.image is not None:
            x, y = self.canvas.canvasx(event.x), self.canvas.canvasy(event.y)
            resolution = f"Resolution: {self.image.shape[1]}x{self.image.shape[0]}"
            dpi = f"DPI: {self.dpi}"
            zoom = f"Zoom: {self.zoom_factor:.2f}x"
            self.root.title(f"Image Deskew and Scale Tool - Coordinates: ({int(x)}, {int(y)}) - {resolution} - {dpi} - {zoom}")
    
    def click_event(self, event):
        if len(self.points) < 4:
            x, y = self.canvas.canvasx(event.x), self.canvas.canvasy(event.y)
            self.points.append((x, y))
            self.canvas.create_oval(x - 5, y - 5, x + 5, y + 5, fill="red")
            
            if len(self.points) == 4:  # Apply transformation after 4 points
                self.apply_perspective_transform()
    
    def prompt_deskew(self):
        self.points = []  # Reset points
        messagebox.showinfo("Deskew Image", "Please click on four points on the image to define the transformation (top-left, top-right, bottom-right, bottom-left).")
    
    def apply_perspective_transform(self):
        pts1 = np.float32(self.points)
        
        width, height = self.image.shape[1], self.image.shape[0]
        pts2 = np.float32([[0, 0], [width, 0], [width, height], [0, height]])
        
        matrix = cv2.getPerspectiveTransform(pts1, pts2)
        self.image = cv2.warpPerspective(self.image, matrix, (width, height))
        self.points = []
        self.display_image()
    
    def adjust_dpi(self):
        new_dpi = simpledialog.askinteger("Adjust DPI", "Enter the new DPI value:", initialvalue=self.dpi)
        if new_dpi is not None:
            self.dpi = new_dpi

    def scale_image(self):
        width_mm = simpledialog.askfloat("Input", "Enter the desired width in mm:")
        height_mm = simpledialog.askfloat("Input", "Enter the desired height in mm:")
        if width_mm is None or height_mm is None:
            return

        width_inch = width_mm / 25.4
        height_inch = height_mm / 25.4

        new_width = int(width_inch * self.dpi)
        new_height = int(height_inch * self.dpi)
        resized_image = cv2.resize(self.image, (new_width, new_height), interpolation=cv2.INTER_CUBIC)

        self.image = resized_image
        self.display_image()

    def mirror_vertical(self):
        if self.image is not None:
            self.image = cv2.flip(self.image, 0)
            self.display_image()

    def mirror_horizontal(self):
        if self.image is not None:
            self.image = cv2.flip(self.image, 1)
            self.display_image()

    def save_image(self):
        if self.image is not None:
            self._save_image()
    
    def save_as_image(self):
        if self.image is not None:
            self._save_image(save_as=True)
    
    def _save_image(self, save_as=False):
        if save_as or not hasattr(self, 'save_path'):
            file_path = filedialog.asksaveasfilename(defaultextension=".png", 
                                                     filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")])
            if file_path:
                self.save_path = file_path
            else:
                return
        else:
            file_path = self.save_path
        
        image_pil = Image.fromarray(self.image)
        image_pil.save(file_path, dpi=(self.dpi, self.dpi))
        messagebox.showinfo("Image Saved", f"Image saved to {file_path}")

if __name__ == "__main__":
    root = tk.Tk()
    editor = ImageEditor(root)
    root.mainloop()
