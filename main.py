import cv2
import tkinter as tk
import numpy as np
import tensorflow as tf

model = tf.keras.models.load_model("handwritten.keras")

SCALE = 10  # 280 / 28


class App:
    def __init__(self, root):
        self.label = tk.Label(root, text="Draw a digit", font=("Arial", 20))
        self.label.pack()

        self.canvas = tk.Canvas(root, width=28 * SCALE, height=28 * SCALE, bg="black")
        self.canvas.pack()

        self.buffer = np.zeros((28, 28), dtype=np.uint8)

        # ✅ correct bindings
        self.canvas.bind("<Button-1>", self.start_draw)
        self.canvas.bind("<B1-Motion>", self.paint)
        self.canvas.bind("<ButtonRelease-1>", self.end_draw)
        self.canvas.bind("<B3-Motion>", self.erase)
        self.canvas.bind("<ButtonRelease-3>", self.end_draw)

        tk.Button(root, text="Clear", command=self.clear).pack()

    def start_draw(self, event):
        self.label.config(text="Drawing...")

    def end_draw(self, event):
        self.predict()

    def paint(self, event):
        x = event.x // SCALE
        y = event.y // SCALE

        if 0 <= x < 28 and 0 <= y < 28:
            for dx in range(-1, 2):
                for dy in range(-1, 2):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < 28 and 0 <= ny < 28:
                        self.buffer[ny, nx] = 255

            self.canvas.create_rectangle(
                x * SCALE,
                y * SCALE,
                (x + 1) * SCALE,
                (y + 1) * SCALE,
                fill="white",
                outline="white",
            )

    def erase(self, event):
        x = event.x // SCALE
        y = event.y // SCALE

        if 0 <= x < 28 and 0 <= y < 28:
            for dx in range(-1, 2):
                for dy in range(-1, 2):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < 28 and 0 <= ny < 28:
                        self.buffer[ny, nx] = 0  # black

            self.canvas.create_rectangle(
                x * SCALE,
                y * SCALE,
                (x + 1) * SCALE,
                (y + 1) * SCALE,
                fill="black",
                outline="black",
            )

    def clear(self):
        self.canvas.delete("all")
        self.buffer.fill(0)

    def predict(self):
        img = self.buffer.copy()

        img = cv2.GaussianBlur(img, (3, 3), 0)
        img = img / 255.0
        img = img.reshape(1, 28, 28)

        prediction = model.predict(img, verbose=0)
        digit = np.argmax(prediction)
        confidence = np.max(prediction)

        self.label.config(text=f"{digit} ({confidence:.2f})")


root = tk.Tk()
root.title("28x28 Digit Recognizer")
App(root)
root.mainloop()
