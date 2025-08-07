import time
from predictor import predvidi_gol
from telegram_bot import posalji_poruku
from api import uzmi_live_utakmice

PROVERI_INTERVAL = 60  # sekundi

print("\n✅ AI Gol Bot je pokrenut...")

while True:
    utakmice = uzmi_live_utakmice()

    for utakmica in utakmice:
        minuta = utakmica['minute']
        if minuta == 70:
            rezultat = predvidi_gol(utakmica)
            if rezultat['verovatnoca'] >= 0.7:
                poruka = f"\n⚠️ Mogući gol uskoro! ({minuta}' min)\n"
                poruka += f"{utakmica['home_team']} vs {utakmica['away_team']}\n"
                poruka += f"Verovatnoća: {rezultat['verovatnoca']*100:.1f}%\n"
                poruka += f"Statistika: {utakmica['shots']} šuteva, xG {utakmica['xg']}, {utakmica['dangerous_attacks']} opasnih napada"
                posalji_poruku(poruka)

    time.sleep(PROVERI_INTERVAL)
