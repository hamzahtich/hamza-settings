# -*- coding: utf-8 -*-
# Hamza Settings V4 - CLEAN - SANS PORN - 17.12.2026
# Repo: hamzahtich / hamza-settings

from Plugins.Plugin import PluginDescriptor
from Screens.Screen import Screen
from Screens.MessageBox import MessageBox
from Components.ActionMap import ActionMap
from Components.Label import Label
from Components.MenuList import MenuList
from enigma import eTimer
import os
import urllib.request
import zipfile
import shutil

PLUGIN_NAME = "Hamza Settings V4"
VERSION = "17.12.2026 - CLEAN - SANS PORN"

# --- الرابط الجديد - النقي ---
GITHUB_ZIP = "https://raw.githubusercontent.com/hamzahtich/hamza-settings/main/Hamza_Settings_14.12.2026.zip"
ZIP_PATH = "/tmp/Hamza_Settings_14.12.2026.zip"
ENIGMA2_DIR = "/etc/enigma2"

# --- كلمات ممنوعة - فلتر الإباحية ---
BANNED_WORDS = [
    "porn", "porno", "xxx", "sex", "sexy", "adult", "erotic",
    "brazzers", "xvideos", "pornhub", "redtube", "xhamster",
    "onlyfans", "playboy", "hustler", "strip", "nude", "hardcore",
    "anal", "blowjob", "milf", "teen", "lesbian", "gay",
    "vivid", "penthouse", "private", "dorcel", "abdos",
    "sexo", "pornô", "érot", "adulte", "coquin", "sexe",
    "hentai", "camgirl", "webcam", "escort", "massage",
]

def is_clean_line(line):
    low = line.lower()
    for w in BANNED_WORDS:
        if w in low:
            return False
    return True

def clean_file(path):
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()
        new_lines = [l for l in lines if is_clean_line(l)]
        if len(new_lines) != len(lines):
            with open(path, 'w', encoding='utf-8') as f:
                f.writelines(new_lines)
            return True
    except:
        pass
    return False

def clean_all_settings():
    removed = 0
    # مسح ملفات البوكيهات الموسخة
    for root, dirs, files in os.walk(ENIGMA2_DIR):
        for fn in files:
            if fn.startswith("userbouquet.") or fn.endswith(".tv") or fn.endswith(".radio"):
                p = os.path.join(root, fn)
                if clean_file(p):
                    removed += 1
                # إلا بقى الملف خاوي - محيه
                try:
                    if os.path.getsize(p) == 0:
                        os.remove(p)
                        removed += 1
                except:
                    pass
    return removed

class HamzaSettingsScreen(Screen):
    skin = """
    <screen name="HamzaSettingsScreen" position="center,center" size="900,550" title="Hamza Settings V4 - CLEAN">
        
        
        
    </screen>
    """

    def __init__(self, session):
        Screen.__init__(self, session)
        self.setTitle("Hamza Settings V4 - CLEAN")
        self["title"] = Label("Hamza Settings V4 - CLEAN - SANS PORN")
        self["info"] = Label("OK = Telecharger | EXIT = Khrouj\nFiltre Anti-Porn Actif - 17.12.2026")
        self.menu_list = [
            "1 - Telecharger Settings Hamza - 17.12.2026 - CLEAN - SANS PORN",
            "2 - Sup
