import tkinter as tk
import math


class JarvisHUD:

    def __init__(self):

        self.window = tk.Tk()

        self.window.title("JARVIS AI 2.0")
        self.window.geometry("1000x700")
        self.window.configure(bg="black")

        self.create_ui()
        self.animate()


    def create_ui(self):

        title = tk.Label(
            self.window,
            text="J.A.R.V.I.S AI 2.0",
            font=("Arial", 32),
            bg="black",
            fg="cyan"
        )

        title.pack(pady=30)


        self.status = tk.Label(
            self.window,
            text="STANDBY",
            font=("Arial", 18),
            bg="black",
            fg="lime"
        )

        self.status.pack()


        self.canvas = tk.Canvas(
            self.window,
            width=400,
            height=400,
            bg="black",
            highlightthickness=0
        )

        self.canvas.pack(pady=40)


        # Central Arc Reactor Circle

        self.canvas.create_oval(
            100,
            100,
            300,
            300,
            outline="cyan",
            width=5
        )


        self.canvas.create_oval(
            140,
            140,
            260,
            260,
            outline="cyan",
            width=3
        )


        self.canvas.create_text(
            200,
            200,
            text="JARVIS",
            fill="cyan",
            font=("Arial", 22, "bold")
        )

    def animate(self):

        if not hasattr(self, "pulse_size"):
            self.pulse_size = 0
            self.growing = True

        self.canvas.delete("pulse")

        if self.growing:
            self.pulse_size += 2

            if self.pulse_size >= 25:
                self.growing = False

        else:
            self.pulse_size -= 2

            if self.pulse_size <= 0:
                self.growing = True

        size = self.pulse_size

        self.canvas.create_oval(
            100 - size,
            100 - size,
            300 + size,
            300 + size,
            outline="cyan",
            width=2,
            tags="pulse"
        )

        self.window.after(
            80,
            self.animate
        )

    def run(self):

        self.window.mainloop()