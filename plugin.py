# -*- coding: utf-8 -*-
# Hamza Settings V4 - CLEAN - 17.12.2026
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
GITHUB_ZIP = "https://raw.githubusercontent.com/hamzahtich/hamza-settings/main/Hamza_Settings_14.12.2026.zip"
ZIP_PATH = "/tmp/Hamza_Settings_14.12.2026.zip"
ENIGMA2_DIR = "/etc/enigma2"

BANNED = ["porn", "xxx", "sex", "adult", "erotic", "brazzers", "xvideos", "pornhub", "onlyfans", "playboy", "hentai", "nude", "hardcore"]

def is_clean(line):
    low = line.lower()
    for w in BANNED:
        if w in low:
            return False
    return True

def clean_file(path):
    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
        new_lines = [l for l in lines if is_clean(l)]
        if len(new_lines) != len(lines):
            with open(path, "w", encoding="utf-8") as f:
                f.writelines(new_lines)
            return True
    except:
        pass
    return False

def clean_all():
    removed = 0
    for root, dirs, files in os.walk(ENIGMA2_DIR):
        for fn in files:
            if fn.startswith("userbouquet.") or fn.endswith(".tv") or fn.endswith(".radio"):
                p = os.path.join(root, fn)
                if clean_file(p):
                    removed += 1
                try:
                    if os.path.getsize(p) == 0:
                        os.remove(p)
                except:
                    pass
    return removed

class HamzaSettingsScreen(Screen):
    def __init__(self, session):
        Screen.__init__(self, session)
        self.setTitle("Hamza Settings V4 - CLEAN")
        self["title"] = Label("Hamza Settings V4 - CLEAN - SANS PORN")
        self["info"] = Label("OK = Telecharger | EXIT = Khrouj")
        self.menu_list = [
            "1 - Telecharger Settings Hamza - 17.12.2026 - CLEAN - SANS PORN",
            "2 - Supprimer les chaines PORN - Nettoyer",
            "3 - Redemarrer Enigma2",
        ]
        self["menu"] = MenuList(self.menu_list)
        self["actions"] = ActionMap(["OkCancelActions", "DirectionActions"], {"ok": self.ok_pressed, "cancel": self.close, "up": self.up, "down": self.down}, -1)

    def up(self):
        self["menu"].up()

    def down(self):
        self["menu"].down()

    def ok_pressed(self):
        idx = self["menu"].getSelectedIndex()
        if idx == 0:
            self.download_settings()
        elif idx == 1:
            self.clean_now()
        elif idx == 2:
            self.restart_enigma()

    def download_settings(self):
        self["info"].setText("Telechargement en cours...")
        self.timer = eTimer()
        try:
            self.timer.callback.append(self.do_download)
        except:
            self.timer.callback = self.do_download
        self.timer.start(100, True)

    def do_download(self):
        try:
            urllib.request.urlretrieve(GITHUB_ZIP, ZIP_PATH)
            with zipfile.ZipFile(ZIP_PATH, "r") as z:
                z.extractall("/tmp/hamza_new")
            src = "/tmp/hamza_new"
            for root, dirs, files in os.walk(src):
                for fn in files:
                    if fn.endswith(".tv") or fn.endswith(".radio") or fn == "lamedb" or fn.startswith("bouquets") or fn.startswith("userbouquet"):
                        shutil.copy(os.path.join(root, fn), os.path.join(ENIGMA2_DIR, fn))
            removed = clean_all()
            shutil.rmtree("/tmp/hamza_new", ignore_errors=True)
            try:
                os.remove(ZIP_PATH)
            except:
                pass
            self.session.open(MessageBox, "Termine ! PORN supprime : %d fichiers" % removed, MessageBox.TYPE_INFO, timeout=5)
            self.restart_timer = eTimer()
            try:
                self.restart_timer.callback.append(self.restart_enigma)
            except:
                self.restart_timer.callback = self.restart_enigma
            self.restart_timer.start(5000, True)
        except Exception as e:
            self.session.open(MessageBox, "Erreur : %s" % str(e), MessageBox.TYPE_ERROR)

    def clean_now(self):
        removed = clean_all()
        self.session.open(MessageBox, "Nettoyage termine : %d fichiers" % removed, MessageBox.TYPE_INFO)
        self.restart_enigma()

    def restart_enigma(self):
        os.system("killall -9 enigma2 &")

def main(session, **kwargs):
    session.open(HamzaSettingsScreen)

def Plugins(**kwargs):
    return [PluginDescriptor(name=PLUGIN_NAME, description="Hamza Settings V4 - CLEAN - 17.12.2026", where=PluginDescriptor.WHERE_PLUGINMENU, fnc=main)]