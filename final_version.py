import os
import subprocess
import sys
import tkinter as tk
from tkinter import messagebox, scrolledtext
from PIL import Image, ImageTk

# ----------------------------
# AUTO INSTALL
# ----------------------------
def install_dependencies():
    for pkg in ["google-generativeai", "pillow"]:
        try:
            __import__(pkg.replace("-", "_"))
        except:
            subprocess.check_call([sys.executable, "-m", "pip", "install", pkg])

install_dependencies()
import google.generativeai as genai

# ----------------------------
# GEMINI CONFIG
# ----------------------------
genai.configure(api_key="YOUR_API_KEY") #GET API KEY FROM https://aistudio.google.com/

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=(
    "You are a chatbot. Keep answers short. "
    "Only if the user asks specifically about your identity (like 'who are you' or 'what are you'), "
    "then reply: 'I am Chatur, a chatbot developed by Legendary 4's.' "
    "Otherwise, answer normally like a friendly chatbot. "
    "If the question is about recent events (after 2024), "
    "say: 'Since I am a conversational chatbot only, I may not have latest info.'"
            )

)

chat_session = model.start_chat()

# ----------------------------
# GUI CLASS
# ----------------------------
class ChaturGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Chatur the Chatbot")
        self.root.geometry("500x600")
        self.root.minsize(400, 500)

        self.current_user = None
        self.dark_mode = False

        # ----------------------------
        # LOGO FIX 
        # ----------------------------
        logo_paths = [
            r"",#ADD_YOUR_PATH_OF_CHATUR_LOGO.PNG
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "chatur_logo.png"),
            "chatur_logo.png"
        ]
        self.logo = None
        for path in logo_paths:
            try:
                self.logo = ImageTk.PhotoImage(Image.open(path).resize((250, 120)))
                break
            except:
                continue

        robot_paths = [
            r"",#ADD_YOUR_PATH_OF_ROBOT_FACE.PNG
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "robot_face.png"),
            "robot_face.png"
        ]
        self.robot = None
        for path in robot_paths:
            try:
                self.robot = ImageTk.PhotoImage(Image.open(path).resize((45, 45)))
                break
            except:
                continue

        self.show_main_menu()

    # ----------------------------
    # THEME
    # ----------------------------
    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        self.apply_theme_to_all()

    def apply_theme_to_all(self):
        bg = "black" if self.dark_mode else "white"
        fg = "white" if self.dark_mode else "black"
        entry_bg = "#222222" if self.dark_mode else "white"

        self.root.configure(bg=bg)

        def apply_recursive(widget):
            try:
                widget.configure(bg=bg, fg=fg)
            except:
                pass
            try:
                if isinstance(widget, tk.Entry):
                    widget.configure(bg=entry_bg, fg=fg, insertbackground=fg)
                    
                    if widget.get() == "Ask me here...":
                        widget.configure(fg="grey")
            except:
                pass
            try:
                if isinstance(widget, scrolledtext.ScrolledText):
                    widget.configure(bg=entry_bg, fg=fg, insertbackground=fg)
            except:
                pass
            for child in widget.winfo_children():
                apply_recursive(child)

        apply_recursive(self.root)

    # ----------------------------
    # MAIN MENU
    # ----------------------------
    def show_main_menu(self):
        self.clear()

        bg = "black" if self.dark_mode else "white"
        fg = "white" if self.dark_mode else "black"
        self.root.configure(bg=bg)

        tk.Button(self.root, text="🌙 DARK THEME" if not self.dark_mode else "☀ LIGHT THEME",
                  command=self.toggle_and_refresh_menu).pack(anchor="ne")

        if self.logo:
            tk.Label(self.root, image=self.logo, bg=bg).pack(pady=10)
        else:
            tk.Label(self.root, text="🤖 CHATUR", font=("Arial", 24, "bold"), bg=bg, fg=fg).pack(pady=10)

        tk.Label(self.root, text="Welcome to Chatur",
                 font=("Arial", 18, "bold"), bg=bg, fg=fg).pack(pady=30)

        tk.Button(self.root, text="Login",
                  width=25, height=2,
                  font=("Arial", 12),
                  command=self.show_login).pack(pady=15)

        tk.Button(self.root, text="Sign Up",
                  width=25, height=2,
                  font=("Arial", 12),
                  command=self.show_signup).pack()

    def toggle_and_refresh_menu(self):
        self.dark_mode = not self.dark_mode
        self.show_main_menu()

    # ----------------------------
    # LOGIN
    # ----------------------------
    def show_login(self):
        self.clear()

        bg = "black" if self.dark_mode else "white"
        fg = "white" if self.dark_mode else "black"
        entry_bg = "#222222" if self.dark_mode else "white"
        self.root.configure(bg=bg)

        tk.Button(self.root, text="🌙 DARK THEME" if not self.dark_mode else "☀ LIGHT THEME",
                  command=self.toggle_and_refresh_login).pack(anchor="ne")

        tk.Label(self.root, text="Login",
                 font=("Arial", 16, "bold"), bg=bg, fg=fg).pack(pady=20)

        tk.Label(self.root, text="Username:", bg=bg, fg=fg).pack()
        self.u = tk.Entry(self.root, width=30, font=("Arial", 12), bg=entry_bg, fg=fg, insertbackground=fg)
        self.u.pack(pady=5)

        tk.Label(self.root, text="Password:", bg=bg, fg=fg).pack()
        self.p = tk.Entry(self.root, show="*", width=30, font=("Arial", 12), bg=entry_bg, fg=fg, insertbackground=fg)
        self.p.pack(pady=5)

        self.show_pass = tk.BooleanVar()
        tk.Checkbutton(self.root, text="Show Password",
                       variable=self.show_pass,
                       command=self.toggle_pass,
                       bg=bg, fg=fg, selectcolor=bg, activebackground=bg).pack()

        tk.Button(self.root, text="Login",
                  width=20, height=2,
                  command=self.login).pack(pady=10)

        tk.Button(self.root, text="Back",
                  command=self.show_main_menu).pack()

    def toggle_and_refresh_login(self):
        self.dark_mode = not self.dark_mode
        self.show_login()

    def toggle_pass(self):
        self.p.config(show="" if self.show_pass.get() else "*")

    # ----------------------------
    # SIGNUP
    # ----------------------------
    def show_signup(self):
        self.clear()

        bg = "black" if self.dark_mode else "white"
        fg = "white" if self.dark_mode else "black"
        entry_bg = "#222222" if self.dark_mode else "white"
        self.root.configure(bg=bg)

        tk.Button(self.root, text="🌙 DARK THEME" if not self.dark_mode else "☀ LIGHT THEME",
                  command=self.toggle_and_refresh_signup).pack(anchor="ne")

        tk.Label(self.root, text="Sign Up",
                 font=("Arial", 16, "bold"), bg=bg, fg=fg).pack(pady=20)

        tk.Label(self.root, text="Username:", bg=bg, fg=fg).pack()
        self.u = tk.Entry(self.root, width=30, font=("Arial", 12), bg=entry_bg, fg=fg, insertbackground=fg)
        self.u.pack(pady=5)

        tk.Label(self.root, text="Password:", bg=bg, fg=fg).pack()
        self.p = tk.Entry(self.root, show="*", width=30, font=("Arial", 12), bg=entry_bg, fg=fg, insertbackground=fg)
        self.p.pack(pady=5)

        self.show_pass = tk.BooleanVar()
        tk.Checkbutton(self.root, text="Show Password",
                       variable=self.show_pass,
                       command=self.toggle_pass,
                       bg=bg, fg=fg, selectcolor=bg, activebackground=bg).pack()

        tk.Button(self.root, text="Sign Up",
                  width=20, height=2,
                  command=self.signup).pack(pady=10)

        tk.Button(self.root, text="Back",
                  command=self.show_main_menu).pack()

    def toggle_and_refresh_signup(self):
        self.dark_mode = not self.dark_mode
        self.show_signup()

    # ----------------------------
    # AUTH
    # ----------------------------
    def login(self):
        u, p = self.u.get().strip(), self.p.get().strip()

        try:
            with open("pass.txt", "r", encoding="utf-8") as f:
                for line in f:
                    a = line.strip().split(":")
                    if len(a) == 2 and u == a[0] and p == a[1]:
                        self.current_user = u
                        self.chat()
                        return
            messagebox.showerror("Error", "Invalid credentials")
        except:
            messagebox.showerror("Error", "No users found")

    def signup(self):
        u, p = self.u.get().strip(), self.p.get().strip()

        if not u or not p:
            messagebox.showwarning("Error", "Fill all fields")
            return

        with open("pass.txt", "a", encoding="utf-8") as f:
            f.write(f"{u}:{p}\n")

        messagebox.showinfo("Success", "Account created")
        self.show_main_menu()

    # ----------------------------
    # CHAT
    # ----------------------------
    def chat(self):
        self.clear()

        bg = "black" if self.dark_mode else "white"
        fg = "white" if self.dark_mode else "black"
        entry_bg = "#222222" if self.dark_mode else "white"
        self.root.configure(bg=bg)

        main = tk.Frame(self.root, bg=bg)
        main.pack(fill="both", expand=True)

        top = tk.Frame(main, bg=bg)
        top.pack(fill="x")

        tk.Label(top, text=f"Hello {self.current_user}!",
                 fg="green",
                 font=("Arial", 12, "bold"), bg=bg).pack(side="left", padx=10)

        # Theme toggle button on chat page
        self.theme_btn = tk.Button(top,
                                   text="🌙 DARK" if not self.dark_mode else "☀ LIGHT",
                                   command=self.toggle_and_refresh_chat)
        self.theme_btn.pack(side="right", padx=5, pady=5)

        robot_label = tk.Label(top, image=self.robot, cursor="hand2", bg=bg)
        robot_label.pack(side="right", padx=10, pady=5)
        robot_label.bind("<Button-1>", self.logout_confirm)

        self.chatbox = scrolledtext.ScrolledText(
            main, font=("Arial", 11), height=18, bg=entry_bg, fg=fg, insertbackground=fg
        )
        self.chatbox.pack(fill="both", expand=True, padx=10, pady=5)

        bottom = tk.Frame(main, bg=bg)
        bottom.pack(fill="x", padx=10, pady=10)

        bottom.columnconfigure(0, weight=1)

        # BIGGER INPUT BOX with ASK ME HERE placeholder
        self.entry = tk.Entry(bottom, font=("Arial", 13), fg="grey",
                              bg=entry_bg, insertbackground=fg)
        self.entry.insert(0, "Ask me here...")
        self.entry.grid(row=0, column=0, sticky="ew", ipady=14)  # ipady=14 makes it bigger

        self.entry.bind("<FocusIn>", self.clear_placeholder)
        self.entry.bind("<FocusOut>", self.add_placeholder)
        self.entry.bind("<Return>", lambda e: self.send())

        tk.Button(bottom, text="Send",
                  width=10, height=2,
                  font=("Arial", 11, "bold"),
                  command=self.send).grid(row=0, column=1, padx=5)

    def toggle_and_refresh_chat(self):
        self.dark_mode = not self.dark_mode
        self.chat()

    # ----------------------------
    # PLACEHOLDER FUNCTIONS
    # ----------------------------
    def clear_placeholder(self, event):
        if self.entry.get() == "Ask me here...":
            self.entry.delete(0, tk.END)
            bg = "black" if self.dark_mode else "white"
            fg = "white" if self.dark_mode else "black"
            entry_bg = "#222222" if self.dark_mode else "white"
            self.entry.config(fg=fg, bg=entry_bg)

    def add_placeholder(self, event):
        if not self.entry.get():
            self.entry.insert(0, "Ask me here...")
            self.entry.config(fg="grey")

    # ----------------------------
    def logout_confirm(self, e=None):
        if messagebox.askyesno("Logout", "Do you want to logout?"):
            self.current_user = None
            self.show_main_menu()

    def send(self):
        msg = self.entry.get().strip()

        if not msg or msg == "Ask me here...":
            return

        self.chatbox.insert(tk.END, f"You: {msg}\n")
        self.entry.delete(0, tk.END)

        try:
            r = chat_session.send_message(msg)
            self.chatbox.insert(tk.END, f"Bot: {r.text}\n\n")
        except Exception as e:
            self.chatbox.insert(tk.END, f"Error: {e}\n")

        self.chatbox.see(tk.END)

    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()


# ----------------------------
# RUN
# ----------------------------
root = tk.Tk()
app = ChaturGUI(root)
root.mainloop()