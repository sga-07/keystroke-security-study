# Keystroke Security Study (Safe Demo)

## 📌 Overview
This project is a **safe, educational demonstration** of keystroke logging concepts.  
This a simple and safer version of my ethical keylogger project which  i designed during my masters tenure , this implementation is **strictly limited to logging input typed into its own application window**. It also includes a simple **detector tab** that scans running processes for suspicious keywords.  

The aim is to **teach and showcase** how keystroke capture works in a transparent, ethical way — without global hooks, clipboard capture, screenshots, or any form of stealth/persistence.  

---

## 🎯 Aim & Scope
- ✅ Provide a **sandboxed environment** where typed input can be logged and displayed safely.  
- ✅ Demonstrate the **basic flow of keystroke logging** without any malicious or stealth elements.  
- ✅ Include an **educational detector** to highlight how one might identify suspicious processes.  
- ✅ Highlight **ethical considerations** when studying or demonstrating such technologies.  

🚫 This project does **not**:  
- Capture system-wide keyboard/mouse activity.  
- Access clipboard or screen content.  
- Send logs over the network or via email.  
- Operate in stealth mode or install persistence.  

---

## 🛠️ Technology Stack
- **Python 3**  
- **Tkinter** — GUI framework  
- **psutil** — process inspection (for the detector tab)  
- **Logging & file handling** — to save/export local logs  

---

## ⚙️ Working of the Application

### 1. Local Keystroke Demo
- Type into the **input box** provided in the app.  
- Each key is captured and shown in the **log panel** below.  
- Logs are visible in real-time and can be:  
  - Cleared with the “Clear Log” button  
  - Exported locally via “Export Log…” (manual save, no network)

### 2. Detector (Educational)
- Enter a list of **keywords** (e.g., `keylog`, `hook`, `pynput`)  
- The app scans running processes and lists any whose **name/command line matches** those keywords.  
- This is **not a malware scanner** — purely an educational illustration of process inspection.

---

## 📸 Screenshots



- **Main Keystroke Demo Tab** — input box + log panel  
  - `docs/screenshots/Screenshot 2025-09-09 043551.png`  
-  **Saving log results** — input box + log panel  
  - `docs/screenshots/Screenshot 2025-09-09 043701.png`
  -  **Saved log results** — input box + log panel  
    - `docs/screenshots/Screenshot 2025-09-09 043820.png`



## 🔐 Ethics & Limitations
- This project is a **safe demo** for learning and portfolio purposes.  
- It does not and cannot monitor other applications or users.  
- All logging is **visible, opt-in, and local**.  
- Detector tab is **best-effort only** — not meant as a real-world security solution.  

For details, see [`docs/ETHICS.md`](docs/ETHICS.md) and [`docs/DISCLAIMER.md`](docs/DISCLAIMER.md).  

---

## 🚀 Setup & Usage

### Prerequisites
- Python 3.9+  
- Install dependencies:
```bash
pip install psutil
```
(On some Linux distros: `sudo apt-get install python3-tk` to enable Tkinter.)

### Run the App
```bash
python -m app.security
```

---

## 📂 Project Structure
```
keystroke-security-study/
├─ app/
│  ├─ security.py        # Tkinter GUI: local-only keystroke demo + detector
│  └─ detector.py        # process scanner (educational, no hooks)
├─ docs/
│  ├─ ETHICS.md
│  └─ DISCLAIMER.md
├─ .gitignore
├─ LICENSE
└─ README.md
```

---

## 📊 Future Improvements
- Add simple **visualizations** of typing speed or patterns.  
- Provide **step-by-step tutorial mode** for teaching keystroke security concepts.  
- Expand detector to include **suspicious network connections** (still safe/visible).  
- Improve UI polish with theming (dark mode, modern widgets).  

---

## 📚 References
- NIST Glossary: [Spyware](https://csrc.nist.gov/glossary/term/spyware)  
- “Keyloggers in Cybersecurity Education” (research use of keyloggers in controlled environments)  
- psutil documentation: https://psutil.readthedocs.io  

---

## 📄 License
This project is licensed under the [MIT License](LICENSE).  
