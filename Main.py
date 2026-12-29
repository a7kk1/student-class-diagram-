import tkinter as tk
from StudentGUI import StudentGUI


def main():

    root = tk.Tk()
    app = StudentGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
