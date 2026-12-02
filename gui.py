
import tkinter as tk
from tkinter import ttk, messagebox



class CybersecurityGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Cybersecurity Incident Tracker")
        self.root.geometry("1150x750")
        self.root.minsize(950, 650)

        # Theme colors
        self.bg = "#101827"
        self.sidebar_color = "#172337"
        self.panel = "#1D2B40"
        self.input_color = "#25364E"
        self.accent = "#405B79"
        self.danger = "#854658"
        self.white = "#F1F5F9"
        self.muted = "#A7B7CB"

        self.root.configure(bg=self.bg)

        self.incident_id = tk.StringVar()
        self.incident_type = tk.StringVar()
        self.severity = tk.StringVar(value="Low")
        self.status = tk.StringVar(value="Open")
        self.search = tk.StringVar()


        self.records = [
            ("101", "Phishing", "High", "Open"),
            ("102", "Malware", "Critical", "Investigating"),
            ("103", "Unauthorized Access", "Medium", "Resolved"),
            ("104", "Ransomware", "Critical", "Open")
        ]

        self.setup_styles()
        self.build_sidebar()
        self.build_pages()
        self.show_page("dashboard")
        self.show_records()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Tracker.Treeview",
            background=self.panel,
            foreground=self.white,
            fieldbackground=self.panel,
            rowheight=34,
            borderwidth=0,
            font=("Arial", 11)
        )

        style.configure(
            "Tracker.Treeview.Heading",
            background=self.input_color,
            foreground=self.white,
            font=("Arial", 10, "bold"),
            padding=10
        )

        style.map(
            "Tracker.Treeview",
            background=[("selected", self.accent)],
            foreground=[("selected", self.white)]
        )

        style.configure(
            "Tracker.TCombobox",
            fieldbackground=self.input_color,
            background=self.input_color,
            foreground=self.white,
            padding=5
        )

    def build_sidebar(self):
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        sidebar = tk.Frame(
            self.root, bg=self.sidebar_color, width=220
        )
        sidebar.grid(row=0, column=0, sticky="ns")
        sidebar.grid_propagate(False)

        tk.Label(
            sidebar, text="⬡ CYBERSEC",
            bg=self.sidebar_color,
            fg="#8AB8D3",
            font=("Arial", 18, "bold")
        ).pack(pady=(35, 4))

        tk.Label(
            sidebar, text="INCIDENT TRACKER",
            bg=self.sidebar_color,
            fg=self.muted,
            font=("Arial", 9)
        ).pack(pady=(0, 40))

        self.sidebar_button(
            sidebar, "Incident Dashboard",
            lambda: self.show_page("dashboard")
        )

        self.sidebar_button(
            sidebar, "About Us",
            lambda: self.show_page("about")
        )

        tk.Label(
            sidebar,
            text="CIST 3470 • Group Project 2",
            bg=self.sidebar_color,
            fg=self.muted,
            font=("Arial", 9)
        ).pack(side="bottom", pady=25)

    def sidebar_button(self, parent, text, command):
        tk.Button(
            parent,
            text=text,
            command=command,
            bg=self.input_color,
            fg=self.white,
            activebackground=self.accent,
            activeforeground=self.white,
            relief="flat",
            anchor="w",
            padx=20,
            pady=14,
            font=("Arial", 11),
            cursor="hand2"
        ).pack(fill="x", padx=12, pady=5)

    def build_pages(self):
        self.content = tk.Frame(self.root, bg=self.bg)
        self.content.grid(row=0, column=1, sticky="nsew")
        self.content.grid_rowconfigure(0, weight=1)
        self.content.grid_columnconfigure(0, weight=1)

        self.dashboard = tk.Frame(self.content, bg=self.bg)
        self.about = tk.Frame(self.content, bg=self.bg)

        for page in (self.dashboard, self.about):
            page.grid(
                row=0, column=0,
                sticky="nsew",
                padx=28, pady=24
            )

        self.build_dashboard()
        self.build_about()

    def show_page(self, name):
        if name == "dashboard":
            self.dashboard.tkraise()
        elif name == "about":
            self.about.tkraise()

    def text_label(self, parent, text, size=11, bold=False):
        return tk.Label(
            parent,
            text=text,
            bg=parent.cget("bg"),
            fg=self.white if bold else self.muted,
            font=("Arial", size, "bold" if bold else "normal")
        )

    def build_dashboard(self):
        page = self.dashboard

        self.text_label(
            page, "Incident Management", 24, True
        ).pack(anchor="w")

        # Summary cards
        cards = tk.Frame(page, bg=self.bg)
        cards.pack(fill="x", pady=(22, 18))

        self.summary_labels = {}

        for key, title in [
            ("total", "TOTAL INCIDENTS"),
            ("open", "OPEN INCIDENTS"),
            ("critical", "CRITICAL INCIDENTS")
        ]:
            card = tk.Frame(
                cards, bg=self.panel,
                padx=18, pady=15
            )
            card.pack(
                side="left", fill="x",
                expand=True, padx=(0, 10)
            )

            self.text_label(
                card, title, 10, True
            ).pack(anchor="w")

            value = tk.Label(
                card, text="0",
                bg=self.panel,
                fg=self.white,
                font=("Arial", 26, "bold")
            )
            value.pack(anchor="w", pady=(5, 0))
            self.summary_labels[key] = value

        # Incident form
        form = tk.Frame(
            page, bg=self.panel, padx=20, pady=18
        )
        form.pack(fill="x")

        self.text_label(
            form, "Incident Details", 14, True
        ).pack(anchor="w", pady=(0, 12))

        fields = tk.Frame(form, bg=self.panel)
        fields.pack(fill="x")

        for column in range(2):
            fields.grid_columnconfigure(column, weight=1)

        self.add_entry(
            fields, "Incident ID",
            self.incident_id, 0, 0
        )
        self.add_entry(
            fields, "Incident Type",
            self.incident_type, 0, 1
        )

        self.add_combobox(
            fields, "Severity", self.severity,
            ["Low", "Medium", "High", "Critical"],
            2, 0
        )
        self.add_combobox(
            fields, "Status", self.status,
            ["Open", "Investigating", "Resolved"],
            2, 1
        )

        buttons = tk.Frame(form, bg=self.panel)
        buttons.pack(anchor="w", pady=(12, 0))

        self.action_button(
            buttons, "Add Incident",
            self.add_clicked, self.accent
        )
        self.action_button(
            buttons, "Update",
            self.update_clicked, self.input_color
        )
        self.action_button(
            buttons, "Delete",
            self.delete_clicked, self.danger
        )
        self.action_button(
            buttons, "Clear",
            self.clear_form, self.input_color
        )

        # Records table
        records_panel = tk.Frame(
            page, bg=self.panel, padx=18, pady=15
        )
        records_panel.pack(
            fill="both", expand=True, pady=(18, 0)
        )

        top = tk.Frame(records_panel, bg=self.panel)
        top.pack(fill="x")

        self.text_label(
            top, "Incident Records", 14, True
        ).pack(side="left")

        search_entry = tk.Entry(
            top,
            textvariable=self.search,
            bg=self.input_color,
            fg=self.white,
            insertbackground=self.white,
            relief="flat",
            font=("Arial", 11),
            width=23
        )
        search_entry.pack(side="right", ipady=6)
        search_entry.bind(
            "<KeyRelease>",
            lambda event: self.show_records()
        )

        table_frame = tk.Frame(records_panel, bg=self.panel)
        table_frame.pack(
            fill="both", expand=True, pady=(12, 0)
        )

        columns = ("id", "type", "severity", "status")

        self.tree = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            selectmode="browse",
            style="Tracker.Treeview"
        )

        for column, heading, width in [
            ("id", "Incident ID", 100),
            ("type", "Incident Type", 220),
            ("severity", "Severity", 130),
            ("status", "Status", 150)
        ]:
            self.tree.heading(column, text=heading)
            self.tree.column(
                column, width=width, anchor="w"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.tree.yview
        )

        self.tree.configure(
            yscrollcommand=scrollbar.set
        )

        scrollbar.pack(side="right", fill="y")
        self.tree.pack(
            side="left", fill="both", expand=True
        )

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.on_select
        )

    def add_entry(self, parent, label, variable, row, col):
        self.text_label(
            parent, label, 10
        ).grid(
            row=row, column=col,
            sticky="w", padx=7
        )

        entry = tk.Entry(
            parent,
            textvariable=variable,
            bg=self.input_color,
            fg=self.white,
            insertbackground=self.white,
            relief="flat",
            font=("Arial", 11)
        )
        entry.grid(
            row=row + 1, column=col,
            sticky="ew", padx=7,
            pady=(5, 12), ipady=7
        )

    def add_combobox(
        self, parent, label, variable,
        values, row, col
    ):
        self.text_label(
            parent, label, 10
        ).grid(
            row=row, column=col,
            sticky="w", padx=7
        )

        combo = ttk.Combobox(
            parent,
            textvariable=variable,
            values=values,
            state="readonly",
            style="Tracker.TCombobox"
        )
        combo.grid(
            row=row + 1, column=col,
            sticky="ew", padx=7,
            pady=(5, 12)
        )

    def action_button(self, parent, label, command, bg):
        tk.Button(
            parent,
            text=label,
            command=command,
            bg=bg,
            fg=self.white,
            activebackground=self.accent,
            activeforeground=self.white,
            relief="flat",
            padx=16,
            pady=9,
            font=("Arial", 10, "bold"),
            cursor="hand2"
        ).pack(side="left", padx=(0, 8))

    def build_about(self):
        page = self.about

        self.text_label(
            page, "About Our Project", 24, True
        ).pack(anchor="w", pady=(0, 20))

        panel = tk.Frame(
            page, bg=self.panel, padx=25, pady=25
        )
        panel.pack(fill="both", expand=True)

        sections = [
            (
                "Cybersecurity Incident Tracker",
                "A Python application for organizing and "
                "managing cybersecurity incident records."
            ),
            (
                "Project Objectives",
                "Create, Read, Update, and Delete incidents "
                "through a user-friendly graphical interface."
            ),
            (
                "Technologies",
                "Python • Tkinter • SQLite (integration pending)"
            ),
            (
                "Development Team",
                "Add your group members' names and roles here."
            ),
            (
                "Course",
                "CIST 3470 — Group Project #2"
            )
        ]

        for heading, description in sections:
            self.text_label(
                panel, heading, 14, True
            ).pack(anchor="w", pady=(6, 5))

            tk.Label(
                panel,
                text=description,
                bg=self.panel,
                fg=self.muted,
                font=("Arial", 11),
                wraplength=650,
                justify="left"
            ).pack(anchor="w", pady=(0, 18))

    def show_records(self):
        # GUI display logic using demonstration records
        keyword = self.search.get().strip().lower()

        for item in self.tree.get_children():
            self.tree.delete(item)

        for record in self.records:
            searchable = " ".join(record).lower()
            if keyword in searchable:
                self.tree.insert(
                    "", "end", values=record
                )

        self.update_summary()

    def update_summary(self):
        # Dashboard cards summarize all demo records
        self.summary_labels["total"].config(
            text=str(len(self.records))
        )
        self.summary_labels["open"].config(
            text=str(sum(
                row[3] == "Open"
                for row in self.records
            ))
        )
        self.summary_labels["critical"].config(
            text=str(sum(
                row[2] == "Critical"
                for row in self.records
            ))
        )

    def on_select(self, event=None):
        selected = self.tree.selection()
        if not selected:
            return

        values = self.tree.item(selected[0], "values")
        if not values:
            return

        self.incident_id.set(values[0])
        self.incident_type.set(values[1])
        self.severity.set(values[2])
        self.status.set(values[3])

    def clear_form(self):
        for item in self.tree.selection():
            self.tree.selection_remove(item)

        self.incident_id.set("")
        self.incident_type.set("")
        self.severity.set("Low")
        self.status.set("Open")



    def add_clicked(self):
        messagebox.showinfo(
            "Add Incident",
            "Connect your group's SQLite INSERT function."
        )

    def update_clicked(self):
        messagebox.showinfo(
            "Update Incident",
            "Connect your group's SQLite UPDATE function."
        )

    def delete_clicked(self):
        if not self.tree.selection():
            messagebox.showwarning(
                "Selection Required",
                "Please select an incident first."
            )
            return

        messagebox.showinfo(
            "Delete Incident",
            "Connect your group's SQLite DELETE function."
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = CybersecurityGUI(root)
    root.mainloop()
