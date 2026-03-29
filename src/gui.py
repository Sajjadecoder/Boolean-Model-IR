import tkinter as tk
from tkinter import ttk, font

from boolean_query import evaluate_query
from proximity_query import proximity_query

TOTAL_DOCS = 56

# ── PALETTE ──────────────────────────────────────────────────────
BG          = "#0b0c10"
BG2         = "#13141a"
BG3         = "#1c1d26"
BORDER      = "#2a2b38"
TEXT        = "#e2e2ee"
MUTED       = "#555568"
ACCENT      = "#6c63ff"
ACCENT2     = "#a78bfa"
SUCCESS     = "#34d399"
ERROR       = "#f87171"
WARN        = "#fbbf24"


class IRApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("IR System")
        self.geometry("780x560")
        self.resizable(False, False)
        self.configure(bg=BG)

        self._build_fonts()
        self._apply_styles()
        self._build_ui()

    # ── FONTS ─────────────────────────────────────────────────────
    def _build_fonts(self):
        self.f_brand  = font.Font(family="Courier New", size=13, weight="bold")
        self.f_title  = font.Font(family="Courier New", size=11, weight="bold")
        self.f_label  = font.Font(family="Courier New", size=9)
        self.f_entry  = font.Font(family="Courier New", size=11)
        self.f_result = font.Font(family="Courier New", size=10)
        self.f_hint   = font.Font(family="Courier New", size=8)
        self.f_tab    = font.Font(family="Courier New", size=9, weight="bold")

    # ── TTK STYLE ─────────────────────────────────────────────────
    def _apply_styles(self):
        style = ttk.Style(self)
        style.theme_use("default")

        # Notebook (tab bar)
        style.configure("TNotebook",
                         background=BG,
                         borderwidth=0,
                         tabmargins=[0, 0, 0, 0])
        style.configure("TNotebook.Tab",
                         background=BG2,
                         foreground=MUTED,
                         font=self.f_tab,
                         padding=[22, 10],
                         borderwidth=0)
        style.map("TNotebook.Tab",
                  background=[("selected", BG3)],
                  foreground=[("selected", ACCENT2)],
                  expand=[("selected", [0, 0, 0, 0])])

    # ── HELPERS ───────────────────────────────────────────────────
    def _card(self, parent, **kwargs):
        """A raised dark card panel."""
        return tk.Frame(parent, bg=BG3,
                        highlightbackground=BORDER,
                        highlightthickness=1,
                        **kwargs)

    def _label(self, parent, text, fg=TEXT, font=None, **kw):
        font = font or self.f_label
        return tk.Label(parent, text=text, fg=fg, bg=parent["bg"], font=font, **kw)

    def _entry(self, parent, textvariable, **kw):
        return tk.Entry(parent,
                        textvariable=textvariable,
                        font=self.f_entry,
                        bg=BG2,
                        fg=TEXT,
                        insertbackground=ACCENT2,
                        relief="flat",
                        highlightbackground=BORDER,
                        highlightcolor=ACCENT,
                        highlightthickness=1,
                        **kw)

    def _button(self, parent, text, command):
        btn = tk.Button(parent,
                        text=text,
                        command=command,
                        bg=ACCENT,
                        fg="#ffffff",
                        activebackground=ACCENT2,
                        activeforeground="#ffffff",
                        font=self.f_tab,
                        relief="flat",
                        cursor="hand2",
                        padx=20, pady=8,
                        bd=0)
        btn.bind("<Enter>", lambda e: btn.config(bg=ACCENT2))
        btn.bind("<Leave>", lambda e: btn.config(bg=ACCENT))
        return btn

    def _divider(self, parent):
        tk.Frame(parent, bg=BORDER, height=1).pack(fill="x", pady=10)

    # ── TOP HEADER ────────────────────────────────────────────────
    def _build_header(self):
        hdr = tk.Frame(self, bg=BG2,
                       highlightbackground=BORDER,
                       highlightthickness=1)
        hdr.pack(fill="x")

        inner = tk.Frame(hdr, bg=BG2)
        inner.pack(fill="x", padx=20, pady=12)

        # Logo dot + brand
        dot = tk.Label(inner, text="●", fg=ACCENT, bg=BG2,
                       font=font.Font(family="Courier New", size=10))
        dot.pack(side="left")

        tk.Label(inner, text="  BOOLEAN IR SYSTEM",
                 fg=TEXT, bg=BG2, font=self.f_brand).pack(side="left")

        tk.Label(inner, text=f"{TOTAL_DOCS} docs indexed",
                 fg=MUTED, bg=BG2, font=self.f_hint).pack(side="right")

    # ── MAIN UI ───────────────────────────────────────────────────
    def _build_ui(self):
        self._build_header()

        nb = ttk.Notebook(self)
        nb.pack(fill="both", expand=True, padx=0, pady=0)

        self._boolean_tab(nb)
        self._proximity_tab(nb)

    # ── BOOLEAN TAB ───────────────────────────────────────────────
    def _boolean_tab(self, nb):
        outer = tk.Frame(nb, bg=BG)
        nb.add(outer, text="  Boolean Search  ")

        # padding wrapper
        wrap = tk.Frame(outer, bg=BG)
        wrap.pack(fill="both", expand=True, padx=30, pady=24)

        # section label
        self._label(wrap, "QUERY", fg=MUTED).pack(anchor="w")
        tk.Frame(wrap, bg=BORDER, height=1).pack(fill="x", pady=(4, 12))

        # search row
        row = tk.Frame(wrap, bg=BG)
        row.pack(fill="x")

        self.query_var = tk.StringVar()
        entry = self._entry(row, self.query_var)
        entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 10))
        entry.bind("<Return>", lambda e: self._run_boolean())

        self._button(row, "SEARCH", self._run_boolean).pack(side="left")

        # hint chips
        hint_row = tk.Frame(wrap, bg=BG)
        hint_row.pack(anchor="w", pady=(10, 0))

        self._label(hint_row, "Try:", fg=MUTED).pack(side="left")
        for chip_text in ["trump AND china", "NOT war", "economy OR jobs"]:
            chip = tk.Label(hint_row,
                            text=f"  {chip_text}  ",
                            fg=ACCENT2, bg=BG3,
                            font=self.f_hint,
                            cursor="hand2",
                            relief="flat",
                            padx=2, pady=2)
            chip.pack(side="left", padx=4)
            chip.bind("<Button-1>", lambda e, q=chip_text: self._set_boolean_query(q))

        # results card
        self._label(wrap, "RESULTS", fg=MUTED).pack(anchor="w", pady=(24, 0))
        tk.Frame(wrap, bg=BORDER, height=1).pack(fill="x", pady=(4, 12))

        self.bool_result_card = self._card(wrap)
        self.bool_result_card.pack(fill="both", expand=True)

        self.bool_result = tk.Label(
            self.bool_result_card,
            text="— awaiting query —",
            fg=MUTED,
            bg=BG3,
            font=self.f_result,
            wraplength=640,
            justify="left",
            anchor="nw",
            padx=16, pady=14)
        self.bool_result.pack(fill="both", expand=True)

    def _set_boolean_query(self, q):
        self.query_var.set(q)
        self._run_boolean()

    def _run_boolean(self):
        query = self.query_var.get().strip()
        if not query:
            self.bool_result.config(text="⚠  Please enter a query.", fg=WARN)
            return

        results = sorted(evaluate_query(query))

        if results:
            count_line = f"✔  {len(results)} document(s) matched\n"
            docs_line  = f"   {results}"
            self.bool_result.config(text=count_line + docs_line, fg=SUCCESS)
        else:
            self.bool_result.config(text="✖  No matching documents found.", fg=ERROR)

    # ── PROXIMITY TAB ─────────────────────────────────────────────
    def _proximity_tab(self, nb):
        outer = tk.Frame(nb, bg=BG)
        nb.add(outer, text="  Proximity Query  ")

        wrap = tk.Frame(outer, bg=BG)
        wrap.pack(fill="both", expand=True, padx=30, pady=24)

        self._label(wrap, "PARAMETERS", fg=MUTED).pack(anchor="w")
        tk.Frame(wrap, bg=BORDER, height=1).pack(fill="x", pady=(4, 16))

        # 3-column fields
        fields_row = tk.Frame(wrap, bg=BG)
        fields_row.pack(fill="x")

        self.t1 = tk.StringVar()
        self.t2 = tk.StringVar()
        self.k  = tk.StringVar()

        for col_idx, (label, var, hint) in enumerate([
            ("TERM 1",     self.t1, "e.g.  trump"),
            ("TERM 2",     self.t2, "e.g.  china"),
            ("WINDOW  K",  self.k,  "e.g.  3"),
        ]):
            col = tk.Frame(fields_row, bg=BG)
            col.pack(side="left", fill="x", expand=True,
                     padx=(0, 16 if col_idx < 2 else 0))

            self._label(col, label, fg=MUTED).pack(anchor="w")
            e = self._entry(col, var, width=18)
            e.pack(fill="x", ipady=8, pady=(4, 2))
            e.bind("<Return>", lambda ev: self._run_proximity())
            self._label(col, hint, fg=MUTED, font=self.f_hint).pack(anchor="w")

        # run button
        btn_row = tk.Frame(wrap, bg=BG)
        btn_row.pack(anchor="w", pady=(18, 0))
        self._button(btn_row, "RUN QUERY", self._run_proximity).pack(side="left")

        # results
        self._label(wrap, "RESULTS", fg=MUTED).pack(anchor="w", pady=(24, 0))
        tk.Frame(wrap, bg=BORDER, height=1).pack(fill="x", pady=(4, 12))

        self.prox_result_card = self._card(wrap)
        self.prox_result_card.pack(fill="both", expand=True)

        self.prox_result = tk.Label(
            self.prox_result_card,
            text="— awaiting query —",
            fg=MUTED,
            bg=BG3,
            font=self.f_result,
            wraplength=640,
            justify="left",
            anchor="nw",
            padx=16, pady=14)
        self.prox_result.pack(fill="both", expand=True)

    def _run_proximity(self):
        t1 = self.t1.get().strip()
        t2 = self.t2.get().strip()
        k  = self.k.get().strip()

        if not t1 or not t2 or not k.isdigit():
            self.prox_result.config(text="⚠  Invalid input — fill all three fields (k must be a number).", fg=WARN)
            return

        results = proximity_query(t1, t2, int(k))

        if results:
            count_line = f"✔  {len(results)} document(s) matched\n"
            docs_line  = f"   {results}"
            self.prox_result.config(text=count_line + docs_line, fg=SUCCESS)
        else:
            self.prox_result.config(text="✖  No matching documents found.", fg=ERROR)


if __name__ == "__main__":
    app = IRApp()
    app.mainloop()