
import tkinter as tk
from tkinter import Menu
from tkinter import filedialog
import ctypes

class App:
    
    def open(self):
        self.file_open_path = filedialog.askopenfilename(title="Open Text File", filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if self.file_open_path:
            with open(self.file_open_path, 'r') as file:
                self.content = file.read()
                self.text.delete("1.0", tk.END)  
                self.text.insert(tk.END, self.content)


    def save(self):
        self.file_save_path = filedialog.asksaveasfilename(title="Save File", filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if self.file_save_path:
            with open(self.file_save_path, "w", encoding="utf-8") as file:
                file.write(self.text.get("1.0", tk.END))


    def new(self):
        self.text.delete("1.0", tk.END)

    def about(self):
        text = """This a Third Party Notepad clone.
                  Fuck You"""
        title = "About This App"
        ctypes.windll.user32.MessageBoxW(0, text, title, 0)


    def text_box(self):
        self.text = tk.Text(self.root, height=500)
        self.text.pack()


    def menu_elements(self):
        self.menubar = Menu(self.root)
        self.filemenu = Menu(self.menubar, tearoff=0)
        self.filemenu.add_command(label="New", command=self.new)
        self.filemenu.add_command(label="Open", command=self.open)
        self.filemenu.add_command(label="Save", command=self.save)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="Exit", command=self.root.quit)
        self.menubar.add_cascade(label="File", menu=self.filemenu)

        self.helpmenu = Menu(self.menubar, tearoff=0)
        self.helpmenu.add_command(label="About...", command=self.about)
        self.menubar.add_cascade(label="Help", menu=self.helpmenu)
        self.text_box()
        


    def run(self):
        self.root = tk.Tk()
        self.root.geometry("500x500")
        self.root.title("Notepad")
        self.menu_elements()
        self.root.config(menu=self.menubar)
        self.root.mainloop()
        

if __name__ == "__main__":

    app = App()
    app.run()