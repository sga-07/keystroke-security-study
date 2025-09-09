# app/detector.py
import psutil

def list_suspicious_processes(keywords=("keylog", "hook", "pynput")):
    """
    Returns a list of dicts: {"pid": int, "name": str, "cmd": str}
    It does NOT hook, capture, or modify anything. Purely informational.
    """
    found = []
    try:
        for p in psutil.process_iter(["pid", "name", "cmdline"]):
            try:
                cmdline = p.info.get("cmdline") or []
                cmd_text = " ".join(cmdline)
                name = p.info.get("name") or ""
                blob = (name + " " + cmd_text).lower()
                if any(k.lower() in blob for k in keywords):
                    found.append({
                        "pid": p.info.get("pid"),
                        "name": name,
                        "cmd": cmd_text
                    })
            except (psutil.AccessDenied, psutil.ZombieProcess):
                pass
            except Exception:
                # best-effort only
                pass
    except Exception:
        pass
    return found
