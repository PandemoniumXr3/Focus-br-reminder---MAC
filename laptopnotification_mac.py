import random
import time
import json
import subprocess
from datetime import date, datetime
from pathlib import Path
from pync import Notifier

# =========================
# BORING STUFF BUT IT'S NEEDED 
# =========================
WORK_MINUTES = 25
BREAK_MINUTES = 5
BLOCKS_PER_CYCLE = 3
END_HOUR = 22
DATA_FILE = Path("focus_data.json")

# =========================
# START WAAWRDE FOCUS BLOCKS
# =========================
block = 1
mode = "LEARNING"

BREAK_MESSAGES = [
    "2e Coffee ☕💧",
    "Schouder en rug losmaken 🫀",
    "2 minuten lopen of jumpen 🚶",
    "Even weg van je scherm 👀",
    "Adem. Reboot. GO. ⚙️"
]

MODE_MESSAGES = {
    "LEARNING": "Codecademy / THM / CISCO / DOEN 🧠",
    "BUILDING": "TRACK IN NOTION / BOUWEN ⚡"
}


# =========================
# DATA OPSLAAN / LADUHHHH
# =========================
def load_data():
    today = str(date.today())

    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)

            saved_date = data.get("date")
            total_blocks = data.get("total_blocks", 0)

            if saved_date != today:
                return {"date": today, "total_blocks": 0}

            return {"date": saved_date, "total_blocks": total_blocks}

        except (json.JSONDecodeError, ValueError, TypeError):
            return {"date": today, "total_blocks": 0}

    return {"date": today, "total_blocks": 0}


def save_data(total_blocks):
    data = {
        "date": str(date.today()),
        "total_blocks": total_blocks
    }

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f)


# =========================
# MAC KUT FUNCTIES
# =========================
def mac_say(text):
    try:
        subprocess.run(["say", text], check=False)
    except Exception as e:
        print(f"say fout: {e}")


def notify(title, message):
    try:
        Notifier.notify(message, title=title)
    except Exception as e:
        print(f"Notificatie fout: {e}")


# =========================
# STOP CHECK POT
# =========================
def should_stop_now():
    return datetime.now().hour >= END_HOUR


# =========================
# COUNTDOWN HAPPY NEW YEARRRR
# =========================
def countdown(minutes, label):
    total_seconds = int(minutes * 60)

    for i in range(total_seconds, 0, -1):
        if should_stop_now():
            print("\nTime to shut down 🌙")
            return False

        mins = i // 60
        secs = i % 60
        print(f"{label} | {mins}:{secs:02d}", end="\r", flush=True)
        time.sleep(1)

    print(" " * 100, end="\r", flush=True)
    return True


# =========================
# SCRIPT START <SCRIPT> AT TUE = TRUE
# =========================
data = load_data()
total_blocks = data["total_blocks"]
current_day = date.today()

notify(
    "Focus.Sys exploit gestart ⚡",
    f"Start in {mode} mode"
)

print("SCRIPT STARTED ⚡")
print(f"Totaal geladen blokken: {total_blocks}")
print(f"Totaal XP geladen: {total_blocks * 10}")
print(f"Auto shutdown om {END_HOUR}:00 🌙")
print("Stop handmatig met CTRL + C\n")


# =========================
# HOOFDLOOP FOCUS SYS    ||
# =========================

try:
    while True:
        # stop als het te laat is
        if should_stop_now():
            print("Time to shut down 🌙")
            break

        # nieuwe dag = reset
        if date.today() != current_day:
            try:
                current_day = date.today()
                total_blocks = 0
                block = 1
                mode = "LEARNING"
                save_data(total_blocks)
                notify(
                    "Nieuwe dag 🌅",
                    "Totaal blokken reset naar 0"
                )
            except Exception as e:
                print(f"Fout bij resetten van de dag: {e}")



        # <WORK SESSIONS>
        work_label = f"{mode} | {MODE_MESSAGES[mode]} | Blok {block}/{BLOCKS_PER_CYCLE} | Totaal {total_blocks}"
        finished_work = countdown(WORK_MINUTES, work_label)

        if not finished_work:
            break

        mac_say(f"FOCUS-BLOCK {block} COMPLETE, 1 block verder GO MIKE GO MIKE")

        total_blocks += 1
        save_data(total_blocks)

        notify(
            f"{mode} | Blok {block}/{BLOCKS_PER_CYCLE} klaar ✅",
            f"{random.choice(BREAK_MESSAGES)}\nTotaal vandaag: {total_blocks}"
        )

        print("BREAK TIME 🍵")

        # <BREAK SESSION>
        finished_break = countdown(BREAK_MINUTES, "Break")

        if not finished_break:
            break

        block += 1

        # Mode switch na x blokken
        if block > BLOCKS_PER_CYCLE:
            mode = "BUILDING" if mode == "LEARNING" else "LEARNING"
            block = 1
            xp = total_blocks * 10

            notify(
                "3 Focus Blocks done! 🏆",
                f"Nu wisselen naar {mode} mode 🛠️"
            )

            notify(
                "Focus.Sys XP Verdiend! ⚡",
                f"Je hebt {xp} XP verdiend! LEVELING UP get theme point m8 🎉"
            )

except KeyboardInterrupt:
    print("\nHandmatig gestopt met CTRL + C ⚡")
    notify("Focus.Sys gestopt 🛑", "Handmatig gestopt")