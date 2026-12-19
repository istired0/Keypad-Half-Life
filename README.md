# Keypad

## **Note: I'm not going to make the keyboard, as the PCB alone costs more than a real one, but I'll be providing a BOM list** 
<img width="1228" height="704" alt="Screenshot 2026-10-11 185405" src="https://github.com/user-attachments/assets/753c054b-e830-4934-9259-8b46e042bbff" />
<img width="619" height="762" alt="Screenshot 2026-10-13 191113" src="https://github.com/user-attachments/assets/8e550d5a-967c-4c5a-98da-c2cb33159db6" />


This is a keypad (& keyboard) made for the Half-life event by Hack-Club.

# Features 
- 2x Knobs                                                                                                                                                                        
- 10x customizable keys
- KMK firmware 

# Connectivity 
This keypad uses a Seeed Xiao RP2040 as its controller which allows for both Bluetooth and wired connection(although Bluetooth connection is still not done). The firmware and driver are written using KMK which was chosen for ease of use and uncomplicated upload to the MC

# Enclosure
No screws needed! The snap design allows easy and fast access in case something goes wrong (hopefully  nothing)
<img width="779" height="792" alt="Screenshot 2026-11-18 151607" src="https://github.com/user-attachments/assets/b50fb15f-e33a-488f-8508-f7df5997be78" />
<img width="1206" height="495" alt="Screenshot 2026-11-18 152224" src="https://github.com/user-attachments/assets/16bedb68-650f-47da-8e55-a57c1887e5fb" />
<img width="1192" height="855" alt="Screenshot 2026-11-18 152541" src="https://github.com/user-attachments/assets/489c42b9-4179-4ee6-b5f8-163c61843aeb" />
Print settings:
- Material: PLA
- Infill: 20%
- Color: Black
- Layer Height: 0.2mm

# Usage

I will be assigning the buttons on the keypad for various custom shortcuts depending on the program; for example, in Fusion 360 I'm planning to assign a button for undo(CTRL+Z), one for redo(SHIFT+CTRL+Z), and one of the encoders for zooming in and out. In Premiere Pro, the same undo/redo shortcuts ; however, the encoder will be assigned for scrubbing the timeline. The other encoder will always be assigned to volume up/down and mute for the click.

# Building Guide
### This guide will be updated with images once I start building the project
1. Gather the parts, a soldering iron, and preferably a heat gun for the diodes
2. Wear a mask or have a duct for the soldering fumes (They're really nasty)
3. Start putting solder on the pads. I'm going to start with the diodes since they are the smallest part of this build and it's much easier with the board still bare.
4. Solder switches and encoders.
5. Solder the MC pins, then the MC on them
6. Check for any excess solder to make sure you won't fry the components
7. Upload the firmware (WIP)
8. Enjoy!


# BOM for Keypad

| Item Name | Qty | Price (total) (USD) | Item link | Notes |
|---|---:|---:|---|---|
| PCB | 1 | $4.00 | [Link](https://github.com/istired0/Really-good-keyboard/blob/main/KeyBad-.zip) | |
| Switches | 1 | $4.91 | [Link](https://www.aliexpress.com/item/1005009607951741.html?mp=1) | |
| Keycaps | 10 | $2.10 | [Link](https://www.aliexpress.com/item/1005009795511586.html?mp=1&pdp_ext_f=%7B%22cart2PdpParams%22%3A%7B%22pdpBusinessMode%22%3A%22retail%22%7D%7D) | |
| Special keycap | 1 | $0.34 | [Link](https://www.aliexpress.com/item/1005009795511586.html?mp=1&pdp_ext_f=%7B%22cart2PdpParams%22%3A%7B%22pdpBusinessMode%22%3A%22retail%22%7D%7D) | |
| Rotary Encoder | 3 | $1.86 | [Link](https://www.aliexpress.com/item/1005008773438800.html?mp=1) | |
| Encoder Cap | 1 | $1.57 | [Link](https://www.aliexpress.com/item/1005006046615939.html?mp=1&pdp_ext_f=%7B%22cart2PdpParams%22%3A%7B%22pdpBusinessMode%22%3A%22retail%22%7D%7D) | |
| Diodes | 1 | $1.10 | [Link](https://www.aliexpress.com/item/1005003394917074.html?mp=1) | |
| Seeed Xiao RP2040 | 1 | $4.90 | [Link](https://www.seeedstudio.com/Seeed-Studio-XIAO-RP2040-Pre-Soldered-p-6333.html) | |
| Pins | 1 | $0.50 | [Link](https://www.aliexpress.com/item/4001198421663.html?algo_exp_id=00f90cdb-f918-42e6-a130-e38f20f6ef74-9&pdp_ext_f=%7B%22order%22%3A%2221710%22%2C%22spu_best_type%22%3A%22price%22%2C%22eval%22%3A%22price%22%2C%22fromPage%22%3A%22search%22%7D&utparam-url=scene%3Asearch%7Cquery_from%3A%7Cx_object_id%3A4001198421663%7C_p_origin_prod%3A) | |
| Case | 1 | $6.00 | [Link](https://hackclub.enterprise.slack.com/archives/C083P4FJM46/p1797086723012629?thread_ts=1797081969.241539&cid=C083P4FJM46)| Won't include it in the price going to print it on my own | 
| Tax & Shipping | | $39.27 | | |
| **Total Price (USD)** | | **$60.55** | | |

# BOM for Keyboard

| Item Name | Qty | Price (total) (USD) | Item link | Notes |
|---|---:|---:|---|---|
| PCB | 1 | $29.80 | [Link](https://github.com/istired0/Really-good-keyboard/blob/main/Keyboard.zip) | |
| Switches | 80 | US $12.88 | [Link](https://www.aliexpress.com/item/1005009607951741.html?mp=1) | |
| Keycaps | 1 | ? | [Link](?) | Chose whatever fits your style |
| Diodes | 1 | $1.10 | [Link](https://www.aliexpress.com/item/1005003394917074.html?mp=1) | |
| SuperMini nRF52840 | 1 | $1.09 | [Link]([https://www.seeedstudio.com/Seeed-Studio-XIAO-RP2040-Pre-Soldered-p-6333.html](https://www.aliexpress.com/item/1005007383375306.html?algo_exp_id=1bddf694-b8c8-4fb0-a9cf-a3815122b5c3-0&pdp_ext_f=%7B%22order%22%3A%224688%22%2C%22spu_best_type%22%3A%22price%22%2C%22eval%22%3A%221%22%2C%22fromPage%22%3A%22search%22%7D&utparam-url=scene%3Asearch%7Cquery_from%3A%7Cx_object_id%3A1005007383375306%7C_p_origin_prod%3A)) | |
| Tax & Shipping | | $97 + keycaps shipping | | |
| **Total Price (USD)** | | **$141.87** | | |
