import tkinter as tk
from PIL import Image, ImageTk
import pygame
import os

pygame.mixer.init()

BASE = os.path.dirname(os.path.abspath(__file__))

def p(file):
    return os.path.join(BASE, file)

def play(file):
    pygame.mixer.music.load(p(file))
    pygame.mixer.music.play()

root = tk.Tk()
root.title("Memes")
root.geometry("350x420")

img1 = ImageTk.PhotoImage(Image.open(p("images/m1.png")).resize((120,120)))
img2 = ImageTk.PhotoImage(Image.open(p("images/m2.png")).resize((120,120)))
img3 = ImageTk.PhotoImage(Image.open(p("images/m3.png")).resize((120,120)))

tk.Button(root, image=img1, command=lambda: play("lucky-lucky.mp3")).pack(pady=10)
tk.Button(root, image=img2, command=lambda: play("oops-someone-got-slapped.mp3")).pack(pady=10)
tk.Button(root, image=img3, command=lambda: play("sound-brue-brue.mp3")).pack(pady=10)


tk.Button(root, text="Стоп звук", command=lambda: pygame.mixer.music.stop()).pack(pady=5)

tk.Button(root, text="Сообщение", command=lambda: print("Нажали кнопку")).pack(pady=5)

root.mainloop()