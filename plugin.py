from Plugins.Plugin import PluginDescriptor
from Screens.MessageBox import MessageBox
from Screens.ChoiceBox import ChoiceBox
import os, urllib.request, zipfile

GITHUB_ZIP = "https://raw.githubusercontent.com/hamzahtich/hamza-settings/main/Hamza_Settings_14.12.2026.zip"
GITHUB_SAT = "https://raw.githubusercontent.com/hamzahtich/hamza-settings/main/satellites.xml"
DATE_FICHIER = "17.12.2026 - CLEAN - SANS PORN"

PORN_WORDS = ["xxx","porn","porno","adult","adulte","sex","sexe","erotic","erotique","playboy","hustler","brazzers","redlight","dorcel","private","vivid","penthouse","babes","اباح","جنس","سكس","بورن"]
def is_porn(name):
    n=name.lower()
    return any(w in n for w in PORN_WORDS)

def clean_porn():
    folder="/etc/enigma2/"
    try:
        for fname in os.listdir(folder):
            if not fname.startswith("userbouquet") and not fname.endswith(".tv"):
                continue
            path=os.path.join(folder,fname)
            try:
                with open(path,"r",encoding="utf-8",errors="ignore") as f:
                    lines=f.readlines()
                new=[]
                skip=False
                for line in lines:
                    if "#DESCRIPTION" in line and is_porn(line):
                        if new and "#SERVICE" in new[-1]:
                            new.pop()
                        continue
                    if "#SERVICE" in line and is_porn(line):
                        skip=True
                        continue
                    if skip and "#DESCRIPTION" in line:
                        skip=False
                        continue
                    new.append(line)
                with open(path,"w",encoding="utf-8") as f:
                    f.writelines(new)
            except: pass
    except: pass

def download_settings(session):
    try:
        urllib.request.urlretrieve(GITHUB_ZIP, "/tmp/Hamza.zip")
        with zipfile.ZipFile("/tmp/Hamza.zip","r") as z:
            z.extractall("/etc/enigma2/")
        clean_porn()
        session.open(MessageBox, "Termine! Settings " + DATE_FICHIER + " - Hamza Htich\n\nتم حذف القنوات الاباحية - التحديث نقي", MessageBox.TYPE_INFO, timeout=3)
        os.system("sleep 2; killall -9 enigma2 &")
    except Exception as e:
        session.open(MessageBox, "Erreur: " + str(e), MessageBox.TYPE_ERROR)

def download_sat(session):
    try:
        urllib.request.urlretrieve(GITHUB_SAT, "/etc/tuxbox/satellites.xml")
        session.open(MessageBox, "Termine satellites.xml!", MessageBox.TYPE_INFO, timeout=3)
    except Exception as e:
        session.open(MessageBox, "Erreur: " + str(e), MessageBox.TYPE_ERROR)

def choice_made(session, choice):
    if not choice: return
    if choice[1]=="settings": download_settings(session)
    elif choice[1]=="sat": download_sat(session)

def update_answer(session, answer):
    # ملي يدخل - و يبان ليه التحديث - إلا دار OK = اييه - يتيليشارجي بوحدو
    if answer:
        download_settings(session)
    else:
        # إلا دار EXIT = لا - يبان ليه المينو القديم
        session.openWithCallback(lambda c: choice_made(session, c), ChoiceBox, title="Hamza Settings V4 - CLEAN - " + DATE_FICHIER, list=[("Telecharger Settings Hamza - " + DATE_FICHIER, "settings"), ("Telecharger satellites.xml", "sat"), ("Quitter", "quit")])

def main(session, **kwargs):
    # هادي هي الخاصية الجديدة - ملي تدخل - يخرج ليك التحديث بوحدو
    session.openWithCallback(lambda a: update_answer(session, a), MessageBox, "Tahdith Jdid - " + DATE_FICHIER + "\n\nHamza Htich - Tanhid 9anawat ibahiya - Tahdith nqi\n\nBghit telechargih daba ?\nOK = Oui - Telecharger\nEXIT = Non - Menu", MessageBox.TYPE_YESNO, timeout=20)

def Plugins(**kwargs):
    return [PluginDescriptor(name="Hamza Settings V4", description="Hamza Htich - CLEAN - " + DATE_FICHIER, where=PluginDescriptor.WHERE_PLUGINMENU, fnc=main, icon="plugin.png")]
