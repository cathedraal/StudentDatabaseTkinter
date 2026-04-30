import tkinter as tk
import pywinstyles
from PIL import Image, ImageFilter

root = tk.Tk()
root.title('test')
root.geometry("800x400")
root.configure(bg='#0d1b2a')


pywinstyles.apply_style(root, style='aero')
pywinstyles.change_header_color(root, color="#003049")

pywinstyles.change_title_color(root, color="white")


label = tk.Label(root, font=('Arial', 16))
label.pack(pady=20)

button = tk.Button(root, text='click me', font=('Arial', 13))
button.pack(pady=10)

root.mainloop()