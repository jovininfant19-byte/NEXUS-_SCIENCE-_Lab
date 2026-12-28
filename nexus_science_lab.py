"""NEXUS SCIENCE LAB - beginner-friendly Python desktop application.

Uses only Python's standard library (Tkinter + SQLite).
Run: python nexus_science_lab.py
"""

import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

APP_BG = "#0b1220"
PANEL_BG = "#121e30"
ACCENT = "#35d7ff"
GREEN = "#72f1b8"
TEXT = "#eaf4ff"
MUTED = "#9eb1c8"


class NexusScienceLab:
    def __init__(self, root):
        self.root = root
        self.root.title("NEXUS SCIENCE LAB")
        self.root.geometry("1100x700")
        self.root.minsize(900, 600)
        self.root.configure(bg=APP_BG)

        self.db = sqlite3.connect("nexus_science_lab.db")
        self.create_database()
        self.setup_style()
        self.build_layout()
        self.show_page("Dashboard")

    def create_database(self):
        self.db.execute("""CREATE TABLE IF NOT EXISTS experiments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            subject TEXT NOT NULL,
            notes TEXT,
            created_at TEXT NOT NULL
        )""")
        self.db.commit()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background=APP_BG)
        style.configure("Panel.TFrame", background=PANEL_BG)
        style.configure("TLabel", background=APP_BG, foreground=TEXT, font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 22, "bold"), foreground=TEXT)
        style.configure("Sub.TLabel", foreground=MUTED, font=("Segoe UI", 10))
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=9,
                        background="#1b3048", foreground=TEXT, borderwidth=0)
        style.map("TButton", background=[("active", "#254765")])
        style.configure("Accent.TButton", background=ACCENT, foreground="#06111d")
        style.map("Accent.TButton", background=[("active", "#8beaff")])
        style.configure("Treeview", background=PANEL_BG, fieldbackground=PANEL_BG,
                        foreground=TEXT, rowheight=28, borderwidth=0)
        style.configure("Treeview.Heading", background="#20334a", foreground=ACCENT,
                        font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[("selected", "#24516a")])

    def build_layout(self):
        header = tk.Frame(self.root, bg=APP_BG, height=72)
        header.pack(fill="x", padx=22, pady=(15, 8))
        tk.Label(header, text="NEXUS", bg=APP_BG, fg=ACCENT,
                 font=("Segoe UI", 23, "bold")).pack(side="left")
        tk.Label(header, text=" SCIENCE LAB", bg=APP_BG, fg=TEXT,
                 font=("Segoe UI", 17, "bold")).pack(side="left", pady=(5, 0))
        tk.Label(header, text="LEARN  •  EXPLORE  •  EXPERIMENT", bg=APP_BG, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).pack(side="right", pady=12)

        body = tk.Frame(self.root, bg=APP_BG)
        body.pack(fill="both", expand=True, padx=18, pady=(0, 18))

        self.sidebar = tk.Frame(body, bg=PANEL_BG, width=205)
        self.sidebar.pack(side="left", fill="y", padx=(0, 14))
        self.sidebar.pack_propagate(False)
        tk.Label(self.sidebar, text="MAIN MENU", bg=PANEL_BG, fg=MUTED,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=18, pady=(20, 12))

        self.pages = {}
        self.content = tk.Frame(body, bg=APP_BG)
        self.content.pack(side="left", fill="both", expand=True)

        menu_items = ["Dashboard", "Chemistry Lab", "Biology Lab", "Physics Lab",
                      "Experiment Manager", "Saved Projects", "About"]
        for item in menu_items:
            btn = tk.Button(self.sidebar, text=item, anchor="w", relief="flat",
                            bg=PANEL_BG, fg=TEXT, activebackground="#203b55",
                            activeforeground=ACCENT, font=("Segoe UI", 10, "bold"),
                            padx=18, pady=12, cursor="hand2",
                            command=lambda name=item: self.show_page(name))
            btn.pack(fill="x", padx=7, pady=2)

        for name in menu_items:
            page = tk.Frame(self.content, bg=APP_BG)
            self.pages[name] = page
            page.place(relx=0, rely=0, relwidth=1, relheight=1)

        self.build_dashboard(self.pages["Dashboard"])
        self.build_chemistry(self.pages["Chemistry Lab"])
        self.build_biology(self.pages["Biology Lab"])
        self.build_physics(self.pages["Physics Lab"])
        self.build_experiments(self.pages["Experiment Manager"])
        self.build_saved(self.pages["Saved Projects"])
        self.build_about(self.pages["About"])

    def show_page(self, name):
        self.pages[name].tkraise()

    def page_heading(self, parent, title, subtitle):
        tk.Label(parent, text=title, bg=APP_BG, fg=TEXT,
                 font=("Segoe UI", 22, "bold")).pack(anchor="w", pady=(8, 4))
        tk.Label(parent, text=subtitle, bg=APP_BG, fg=MUTED,
                 font=("Segoe UI", 10)).pack(anchor="w", pady=(0, 18))

    def panel(self, parent, title):
        box = tk.Frame(parent, bg=PANEL_BG, padx=18, pady=16,
                       highlightthickness=1, highlightbackground="#20334a")
        tk.Label(box, text=title, bg=PANEL_BG, fg=ACCENT,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(0, 10))
        return box

    def build_dashboard(self, page):
        self.page_heading(page, "Science Dashboard", "Your simple workspace for exploring three science subjects.")
        cards = tk.Frame(page, bg=APP_BG)
        cards.pack(fill="x")
        for title, desc, color, target in [
            ("CHEMISTRY", "Explore elements and states of matter", ACCENT, "Chemistry Lab"),
            ("BIOLOGY", "Record trees and observe nature", GREEN, "Biology Lab"),
            ("PHYSICS", "Calculate voltage, current and resistance", "#b69cff", "Physics Lab")]:
            card = tk.Frame(cards, bg=PANEL_BG, padx=17, pady=18,
                            highlightthickness=1, highlightbackground="#20334a")
            card.pack(side="left", fill="both", expand=True, padx=(0, 10))
            tk.Label(card, text=title, bg=PANEL_BG, fg=color,
                     font=("Segoe UI", 13, "bold")).pack(anchor="w")
            tk.Label(card, text=desc, bg=PANEL_BG, fg=MUTED,
                     wraplength=190, justify="left").pack(anchor="w", pady=12)
            ttk.Button(card, text="Open Lab", command=lambda t=target: self.show_page(t)).pack(anchor="w")

        info = self.panel(page, "WELCOME TO NEXUS")
        info.pack(fill="x", pady=18)
        tk.Label(info, text="Choose a lab from the left menu. You can try a basic science calculator,\n"
                           "save experiment notes, and review your saved projects. Your experiment\n"
                           "notes are stored locally on this computer.",
                 bg=PANEL_BG, fg=TEXT, justify="left", font=("Segoe UI", 11)).pack(anchor="w")

    def build_chemistry(self, page):
        self.page_heading(page, "Chemistry Lab", "A simple element reference and states-of-matter explorer.")
        element_box = self.panel(page, "QUICK ELEMENT REFERENCE")
        element_box.pack(fill="x", pady=(0, 14))
        row = tk.Frame(element_box, bg=PANEL_BG)
        row.pack(fill="x")
        tk.Label(row, text="Choose an element:", bg=PANEL_BG, fg=TEXT).pack(side="left")
        self.element_var = tk.StringVar(value="Oxygen")
        combo = ttk.Combobox(row, textvariable=self.element_var, state="readonly", width=20,
                             values=["Hydrogen", "Helium", "Carbon", "Nitrogen", "Oxygen", "Sodium", "Iron", "Gold"])
        combo.pack(side="left", padx=10)
        ttk.Button(row, text="Show Details", command=self.show_element).pack(side="left")
        self.element_result = tk.Label(element_box, text="Oxygen (O) — Atomic number: 8",
                                       bg=PANEL_BG, fg=GREEN, font=("Segoe UI", 12, "bold"))
        self.element_result.pack(anchor="w", pady=(14, 0))

        state_box = self.panel(page, "STATES OF MATTER")
        state_box.pack(fill="x")
        tk.Label(state_box, text="Select a temperature in °C to see a simple water-state estimate.",
                 bg=PANEL_BG, fg=MUTED).pack(anchor="w")
        self.temp_var = tk.StringVar(value="25")
        temp_row = tk.Frame(state_box, bg=PANEL_BG)
        temp_row.pack(anchor="w", pady=12)
        tk.Label(temp_row, text="Temperature (°C):", bg=PANEL_BG, fg=TEXT).pack(side="left")
        tk.Entry(temp_row, textvariable=self.temp_var, width=12, bg="#20334a", fg=TEXT,
                 insertbackground=TEXT, relief="flat").pack(side="left", padx=10, ipady=6)
        ttk.Button(temp_row, text="Check State", command=self.check_water_state).pack(side="left")
        self.state_result = tk.Label(state_box, text="At 25°C, water is usually liquid.",
                                     bg=PANEL_BG, fg=GREEN, font=("Segoe UI", 12, "bold"))
        self.state_result.pack(anchor="w")

    def show_element(self):
        data = {
            "Hydrogen": "Hydrogen (H) — Atomic number: 1 — Non-metal",
            "Helium": "Helium (He) — Atomic number: 2 — Noble gas",
            "Carbon": "Carbon (C) — Atomic number: 6 — Non-metal",
            "Nitrogen": "Nitrogen (N) — Atomic number: 7 — Non-metal",
            "Oxygen": "Oxygen (O) — Atomic number: 8 — Non-metal",
            "Sodium": "Sodium (Na) — Atomic number: 11 — Alkali metal",
            "Iron": "Iron (Fe) — Atomic number: 26 — Transition metal",
            "Gold": "Gold (Au) — Atomic number: 79 — Transition metal",
        }
        self.element_result.config(text=data.get(self.element_var.get(), "Element not found."))

    def check_water_state(self):
        try:
            temp = float(self.temp_var.get())
        except ValueError:
            messagebox.showerror("Invalid temperature", "Please enter a number, such as 25 or 100.")
            return
        if temp <= 0:
            state = "solid (ice)"
        elif temp >= 100:
            state = "gas (water vapour)"
        else:
            state = "liquid"
        self.state_result.config(text=f"At {temp:g}°C, water is usually {state} at normal air pressure.")

    def build_biology(self, page):
        self.page_heading(page, "Biology Lab", "A small nature tracker for recording trees and plants.")
        box = self.panel(page, "ADD A TREE OR PLANT")
        box.pack(fill="x", pady=(0, 14))
        self.plant_name = tk.StringVar()
        self.plant_location = tk.StringVar()
        for label, var in [("Plant / tree name:", self.plant_name), ("Location:", self.plant_location)]:
            line = tk.Frame(box, bg=PANEL_BG)
            line.pack(fill="x", pady=5)
            tk.Label(line, text=label, bg=PANEL_BG, fg=TEXT, width=18, anchor="w").pack(side="left")
            tk.Entry(line, textvariable=var, bg="#20334a", fg=TEXT, insertbackground=TEXT,
                     relief="flat").pack(side="left", fill="x", expand=True, ipady=7)
        ttk.Button(box, text="Save Plant Record", style="Accent.TButton",
                   command=self.save_plant).pack(anchor="w", pady=(10, 0))
        self.plant_records = []
        self.plant_list = tk.Listbox(page, bg=PANEL_BG, fg=TEXT, selectbackground="#24516a",
                                     relief="flat", font=("Segoe UI", 10), height=9)
        self.plant_list.pack(fill="both", expand=True)
        self.plant_list.insert("end", "Sample: Neem — School garden")
        self.plant_list.insert("end", "Sample: Banyan — Park")

    def save_plant(self):
        name = self.plant_name.get().strip()
        location = self.plant_location.get().strip() or "Location not specified"
        if not name:
            messagebox.showwarning("Missing name", "Enter a plant or tree name first.")
            return
        self.plant_list.insert("end", f"{name} — {location}")
        self.plant_name.set("")
        self.plant_location.set("")

    def build_physics(self, page):
        self.page_heading(page, "Physics Lab", "Use Ohm's law to calculate voltage, current or resistance.")
        box = self.panel(page, "OHM'S LAW CALCULATOR")
        box.pack(fill="x")
        tk.Label(box, text="Formula: Voltage = Current × Resistance (V = I × R)",
                 bg=PANEL_BG, fg=GREEN, font=("Segoe UI", 11, "bold")).pack(anchor="w", pady=(0, 12))
        self.current_var = tk.StringVar(value="2")
        self.resistance_var = tk.StringVar(value="5")
        for label, var, unit in [("Current (amperes):", self.current_var, "A"),
                                 ("Resistance (ohms):", self.resistance_var, "Ω")]:
            line = tk.Frame(box, bg=PANEL_BG)
            line.pack(anchor="w", pady=6)
            tk.Label(line, text=label, bg=PANEL_BG, fg=TEXT, width=22, anchor="w").pack(side="left")
            tk.Entry(line, textvariable=var, width=16, bg="#20334a", fg=TEXT,
                     insertbackground=TEXT, relief="flat").pack(side="left", ipady=6)
            tk.Label(line, text=unit, bg=PANEL_BG, fg=MUTED).pack(side="left", padx=8)
        ttk.Button(box, text="Calculate Voltage", style="Accent.TButton",
                   command=self.calculate_voltage).pack(anchor="w", pady=12)
        self.voltage_result = tk.Label(box, text="Result: —", bg=PANEL_BG, fg=ACCENT,
                                       font=("Segoe UI", 15, "bold"))
        self.voltage_result.pack(anchor="w")
        note = self.panel(page, "LEARN")
        note.pack(fill="x", pady=16)
        tk.Label(note, text="Current is the flow of electric charge. Resistance opposes that flow.\n"
                           "This calculator uses the basic DC form of Ohm's law.",
                 bg=PANEL_BG, fg=TEXT, justify="left").pack(anchor="w")

    def calculate_voltage(self):
        try:
            current = float(self.current_var.get())
            resistance = float(self.resistance_var.get())
        except ValueError:
            messagebox.showerror("Invalid values", "Enter numbers for current and resistance.")
            return
        voltage = current * resistance
        self.voltage_result.config(text=f"Result: {voltage:g} volts (V)")

    def build_experiments(self, page):
        self.page_heading(page, "Experiment Manager", "Create and save simple experiment notes on this computer.")
        box = self.panel(page, "NEW EXPERIMENT")
        box.pack(fill="x", pady=(0, 14))
        self.exp_title = tk.StringVar()
        self.exp_subject = tk.StringVar(value="Chemistry")
        tk.Label(box, text="Experiment title:", bg=PANEL_BG, fg=TEXT).pack(anchor="w")
        tk.Entry(box, textvariable=self.exp_title, bg="#20334a", fg=TEXT,
                 insertbackground=TEXT, relief="flat").pack(fill="x", pady=(4, 10), ipady=7)
        line = tk.Frame(box, bg=PANEL_BG)
        line.pack(fill="x", pady=(0, 8))
        tk.Label(line, text="Subject:", bg=PANEL_BG, fg=TEXT).pack(side="left")
        ttk.Combobox(line, textvariable=self.exp_subject, state="readonly",
                     values=["Chemistry", "Biology", "Physics", "Other"], width=18).pack(side="left", padx=10)
        tk.Label(box, text="Notes:", bg=PANEL_BG, fg=TEXT).pack(anchor="w")
        self.exp_notes = tk.Text(box, height=5, bg="#20334a", fg=TEXT,
                                 insertbackground=TEXT, relief="flat", wrap="word")
        self.exp_notes.pack(fill="x", pady=5)
        ttk.Button(box, text="Save Experiment", style="Accent.TButton",
                   command=self.save_experiment).pack(anchor="w", pady=(8, 0))

    def save_experiment(self):
        title = self.exp_title.get().strip()
        notes = self.exp_notes.get("1.0", "end").strip()
        subject = self.exp_subject.get()
        if not title:
            messagebox.showwarning("Missing title", "Enter an experiment title.")
            return
        self.db.execute("INSERT INTO experiments (title, subject, notes, created_at) VALUES (?, ?, ?, ?)",
                        (title, subject, notes, datetime.now().strftime("%Y-%m-%d %H:%M")))
        self.db.commit()
        self.exp_title.set("")
        self.exp_notes.delete("1.0", "end")
        messagebox.showinfo("Saved", "Your experiment has been saved.")
        self.refresh_saved()

    def build_saved(self, page):
        self.page_heading(page, "Saved Projects", "Experiments saved in your local NEXUS database.")
        tools = tk.Frame(page, bg=APP_BG)
        tools.pack(fill="x", pady=(0, 10))
        ttk.Button(tools, text="Refresh", command=self.refresh_saved).pack(side="left")
        ttk.Button(tools, text="Delete Selected", command=self.delete_selected).pack(side="left", padx=8)
        columns = ("id", "title", "subject", "date")
        self.saved_tree = ttk.Treeview(page, columns=columns, show="headings", height=15)
        for col, label, width in [("id", "ID", 55), ("title", "Experiment", 300),
                                  ("subject", "Subject", 130), ("date", "Saved", 160)]:
            self.saved_tree.heading(col, text=label)
            self.saved_tree.column(col, width=width, anchor="w")
        self.saved_tree.pack(fill="both", expand=True)
        self.refresh_saved()

    def refresh_saved(self):
        if not hasattr(self, "saved_tree"):
            return
        for item in self.saved_tree.get_children():
            self.saved_tree.delete(item)
        rows = self.db.execute("SELECT id, title, subject, created_at FROM experiments ORDER BY id DESC").fetchall()
        for row in rows:
            self.saved_tree.insert("", "end", values=row)

    def delete_selected(self):
        selected = self.saved_tree.selection()
        if not selected:
            messagebox.showwarning("No selection", "Select an experiment to delete.")
            return
        if not messagebox.askyesno("Confirm delete", "Delete the selected experiment? This cannot be undone."):
            return
        for item in selected:
            exp_id = self.saved_tree.item(item, "values")[0]
            self.db.execute("DELETE FROM experiments WHERE id = ?", (exp_id,))
        self.db.commit()
        self.refresh_saved()

    def build_about(self, page):
        self.page_heading(page, "About NEXUS", "A small beginner-friendly science learning application.")
        box = self.panel(page, "PROJECT INFORMATION")
        box.pack(fill="x")
        tk.Label(box, text="NEXUS SCIENCE LAB brings together basic Chemistry, Biology and Physics tools.\n\n"
                           "• Chemistry: element facts and a water temperature activity.\n"
                           "• Biology: a simple plant and tree record list.\n"
                           "• Physics: an Ohm's law voltage calculator.\n"
                           "• Experiments: save and delete experiment notes.\n\n"
                           "Built with Python's Tkinter and SQLite libraries. No extra packages are required.",
                 bg=PANEL_BG, fg=TEXT, justify="left", font=("Segoe UI", 11)).pack(anchor="w")

    def close(self):
        self.db.close()
        self.root.destroy()


def main():
    root = tk.Tk()
    app = NexusScienceLab(root)
    root.protocol("WM_DELETE_WINDOW", app.close)
    root.mainloop()


if __name__ == "__main__":
    main()
