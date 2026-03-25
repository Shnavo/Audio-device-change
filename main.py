import os
import subprocess


def check_state():
    if not os.path.isfile("state.txt"):
        f = open("state.txt", "x")
        f.write("wireless")
    with open("state.txt") as f:
        return f.read()


def change_state(state):
    wired_mic = "Microphone"
    wireless_mic = "Razer_Mic"
    wired_speakers = "Speakers"
    wireless_speakers = "Razer_Speakers"

    nircmd_path = os.path.join(os.getcwd(), "nircmd-x64\\nircmd.exe")

    if state == "wired":
        commands = [
            # Set microphone
            f"{nircmd_path} setdefaultsounddevice {wireless_mic} 1",
            f"{nircmd_path} setdefaultsounddevice {wireless_mic} 2",
            # Set Headphones
            f"{nircmd_path} setdefaultsounddevice {wireless_speakers} 1",
            f"{nircmd_path} setdefaultsounddevice {wireless_speakers} 2",
        ]
        for cmd in commands:
            subprocess.run(cmd, shell=True)
        with open("state.txt", "w") as f:
            f.write("wireless")

    if state == "wireless":
        commands = [
            # Set microphone
            f"{nircmd_path} setdefaultsounddevice {wired_mic} 1",
            f"{nircmd_path} setdefaultsounddevice {wired_mic} 2",
            # Set Headphones
            f"{nircmd_path} setdefaultsounddevice {wired_speakers} 1",
            f"{nircmd_path} setdefaultsounddevice {wired_speakers} 2",
        ]
        for cmd in commands:
            subprocess.run(cmd, shell=True)
        with open("state.txt", "w") as f:
            f.write("wired")


if __name__ == "__main__":
    state = check_state()
    change_state(state)

# os.system(f"{nircmd_path} setdefaultsounddevice {wireless_mic} 1")
# os.system(f"{nircmd_path} setdefaultsounddevice {wireless_mic} 2")

# def audio_change():
