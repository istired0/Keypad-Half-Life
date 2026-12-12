import microcontroller

from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.hid import HIDModes
from kmk.modules.layers import Layers
from kmk.scanners import DiodeOrientation
from kmk.extensions.media_keys import MediaKeys

keyboard = KMKKeyboard()

keyboard.col_pins = (
    microcontroller.pin.P0_06,
    microcontroller.pin.P0_08,
    microcontroller.pin.P0_17,
    microcontroller.pin.P0_20,
    microcontroller.pin.P0_22,
    microcontroller.pin.P0_24,
    microcontroller.pin.P1_00,
    microcontroller.pin.P0_11,
    microcontroller.pin.P1_04,
    microcontroller.pin.P1_06,
    microcontroller.pin.P0_31,
    microcontroller.pin.P0_29,
    microcontroller.pin.P0_02,
    microcontroller.pin.P1_15,
)

keyboard.row_pins = (
    microcontroller.pin.P1_13,
    microcontroller.pin.P1_11,
    microcontroller.pin.P0_10,
    microcontroller.pin.P0_09,
    microcontroller.pin.P1_01,
    microcontroller.pin.P1_02,
)

keyboard.diode_orientation = DiodeOrientation.COL2ROW
keyboard.modules.append(Layers())
keyboard.extensions.append(MediaKeys())

base_layer = [

    KC.ESC, KC.F1, KC.F2, KC.F3, KC.F4, KC.F5, KC.F6,
    KC.F7, KC.F8, KC.NO, KC.F9, KC.F10, KC.F11, KC.F12,

    KC.GRAVE, KC.N1, KC.N2, KC.N3, KC.N4, KC.N5, KC.N6,
    KC.N7, KC.N8, KC.N9, KC.N0, KC.MINUS, KC.EQUAL, KC.BSPC,

    KC.TAB, KC.Q, KC.W, KC.E, KC.R, KC.T, KC.Y,
    KC.U, KC.I, KC.O, KC.P, KC.LBRC, KC.NO, KC.RBRC,

    KC.BSLS, KC.CAPS, KC.A, KC.S, KC.D, KC.F, KC.G,
    KC.H, KC.J, KC.K, KC.L, KC.SCLN, KC.QUOT, KC.NO,

    KC.ENTER, KC.LSHIFT, KC.Z, KC.X, KC.C, KC.V, KC.B,
    KC.N, KC.M, KC.COMM, KC.DOT, KC.SLSH, KC.RSHIFT, KC.UP,

    KC.LCTRL, KC.LGUI, KC.LALT, KC.NO, KC.NO, KC.NO, KC.SPC,
    KC.NO, KC.NO, KC.NO, KC.MO(1), KC.LEFT, KC.DOWN, KC.RIGHT,
]

fn_layer = [

    KC.HID, KC.MUTE, KC.VOLD, KC.VOLU, KC.MPRV, KC.MPLY, KC.MNXT,
    KC.TRNS, KC.TRNS, KC.NO, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS,

    KC.TRNS, KC.F1, KC.F2, KC.F3, KC.F4, KC.F5, KC.F6,
    KC.F7, KC.F8, KC.F9, KC.F10, KC.F11, KC.F12, KC.DEL,

    KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS,
    KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.NO, KC.TRNS,

    KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS,
    KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.NO,

    KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS,
    KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS,

    KC.TRNS, KC.TRNS, KC.TRNS, KC.NO, KC.NO, KC.NO, KC.TRNS,
    KC.NO, KC.NO, KC.NO, KC.TRNS, KC.TRNS, KC.TRNS, KC.TRNS,
]

keyboard.keymap = [base_layer, fn_layer]

if __name__ == '__main__':
    keyboard.go(
        hid_type=HIDModes.USB,
        secondary_hid_type=HIDModes.BLE,
        ble_name='Keyboard',
    )
