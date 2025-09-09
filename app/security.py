# app/security.py
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import tkinter.font as tkFont
from detector import list_suspicious_processes

class App:
    def __init__(self, root):
        root.title("Keystroke Security Study (Safe Demo)")
        width, height = 680, 520
        sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
        root.geometry(f"{width}x{height}+{int((sw-width)/2)}+{int((sh-height)/2)}")
        root.resizable(False, False)

        # ===== Menubar =====
        menubar = tk.Menu(root)
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="Export log…", command=self._export_log)
        filemenu.add_separator()
        filemenu.add_command(label="Exit", command=root.quit)
        menubar.add_cascade(label="File", menu=filemenu)
        helpmenu = tk.Menu(menubar, tearoff=0)
        helpmenu.add_command(label="About", command=self._about)
        menubar.add_cascade(label="Help", menu=helpmenu)
        root.config(menu=menubar)

        # ===== Title =====
        title = tk.Label(root, text="Keystroke Security Study", bg="#1974cf",
                         fg="white", font=tkFont.Font(size=20, weight="bold"))
        title.pack(fill="x")

        # ===== Notebook (Tabs) =====
        nb = ttk.Notebook(root)
        nb.pack(expand=True, fill="both", padx=12, pady=12)

        # === Tab 1: Local-only Keystroke Demo ===
        self.tab_demo = ttk.Frame(nb)
        nb.add(self.tab_demo, text="Local Keystroke Demo")

        info = ("Type in the box below. This demo ONLY logs keys typed in THIS window.\n"
                "• No global hooks • No clipboard • No screenshots • No network.")
        ttk.Label(self.tab_demo, text=info).pack(anchor="w", padx=6, pady=(6, 8))

        ttk.Label(self.tab_demo, text="Input area (type here):").pack(anchor="w", padx=6)
        self.text_area = tk.Text(self.tab_demo, height=10, wrap="word")
        self.text_area.pack(fill="x", padx=6, pady=(0, 10))
        self.text_area.bind("<Key>", self._on_key_local)

        ttk.Label(self.tab_demo, text="Log (local-only, derived from this window):").pack(anchor="w", padx=6)
        self.log_box = tk.Text(self.tab_demo, height=8, state="disabled", wrap="none")
        self.log_box.pack(fill="both", expand=False, padx=6, pady=(0, 8))

        btns = ttk.Frame(self.tab_demo)
        btns.pack(anchor="w", padx=6, pady=(0, 6))
        ttk.Button(btns, text="Clear Log", command=self._clear_log).pack(side="left")
        ttk.Button(btns, text="Export Log…", command=self._export_log).pack(side="left", padx=(8, 0))

        # === Tab 2: Detector (educational, no hooks) ===
        self.tab_detector = ttk.Frame(nb)
        nb.add(self.tab_detector, text="Detector (Educational)")

        det_info = ("This tool DOES NOT hook input. It only lists running processes and highlights\n"
                    "those whose name/command line matches given keywords (e.g., 'keylog', 'hook').\n"
                    "Use this for discussion/learning — it is NOT a malware detector.")
        ttk.Label(self.tab_detector, text=det_info).pack(anchor="w", padx=6, pady=(6, 8))

        kw_row = ttk.Frame(self.tab_detector)
        kw_row.pack(fill="x", padx=6, pady=(0, 6))
        ttk.Label(kw_row, text="Keywords (comma-separated):").pack(side="left")
        self.kw_var = tk.StringVar(value="keylog, hook, pynput")
        ttk.Entry(kw_row, textvariable=self.kw_var, width=40).pack(side="left", padx=(6, 6))
        ttk.Button(kw_row, text="Scan", command=self._scan_detector).pack(side="left")

        # Treeview for results
        columns = ("pid", "name", "cmd")
        self.tree = ttk.Treeview(self.tab_detector, columns=columns, show="headings", height=12)
        for col, text, w in (("pid", "PID", 80), ("name", "Process Name", 180), ("cmd", "Command Line", 360)):
            self.tree.heading(col, text=text)
            self.tree.column(col, width=w, anchor="w")
        self.tree.pack(fill="both", expand=True, padx=6, pady=(4, 6))

    # ===== Demo Tab Methods =====
    def _on_key_local(self, event):
        ch = event.char if event.char else f"[{event.keysym}]"
        self._append_log(ch)

    def _append_log(self, text):
        self.log_box.config(state="normal")
        self.log_box.insert("end", text)
        self.log_box.see("end")
        self.log_box.config(state="disabled")

    def _clear_log(self):
        self.log_box.config(state="normal")
        self.log_box.delete("1.0", "end")
        self.log_box.config(state="disabled")

    def _export_log(self):
        content = self.log_box.get("1.0", "end-1c")
        if not content.strip():
            messagebox.showinfo("Export", "Nothing to export.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".txt",
                                            filetypes=[("Text files","*.txt"), ("All files","*.*")])
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            messagebox.showinfo("Export", f"Saved to {path}")

    def _about(self):
        messagebox.showinfo(
            "About",
            "Keystroke Security Study (Safe Demo)\n"
            "Logs only what you type into this app’s input box.\n"
            "No global hooks, no clipboard, no screenshots, no network."
        )

    # ===== Detector Tab Method =====
    def _scan_detector(self):
        # Clear existing rows
        for row in self.tree.get_children():
            self.tree.delete(row)

        raw = self.kw_var.get().strip()
        keywords = [k.strip() for k in raw.split(",") if k.strip()]
        results = list_suspicious_processes(tuple(keywords) if keywords else ())

        if not results:
            messagebox.showinfo("Detector", "No processes matched the provided keywords.")
            return

        for item in results:
            self.tree.insert("", "end", values=(item.get("pid"), item.get("name"), item.get("cmd")))

if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
