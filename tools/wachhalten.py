"""Hält den PC wach, solange dieses Programm läuft. Ändert keine Windows-Einstellungen.

Nur am Netzteil; auf Akku gilt der normale Energiesparmodus. Der Bildschirm darf ausgehen und gesperrt bleiben,
der Deckel muss offen bleiben: Zuklappen schickt den PC trotzdem in den Standby.
Beenden: Strg+C bzw. Prozess beenden, sonst automatisch nach der angegebenen Zahl Stunden (Standard 8).

  python tools/wachhalten.py [STUNDEN]
"""
import argparse
import ctypes
import sys
import time
from ctypes import wintypes

SYSTEM_REQUIRED, EXECUTION_REQUIRED = 1, 3   # 1: kein Standby, 3: Programme im modernen Standby nicht anhalten


class ReasonContext(ctypes.Structure):
    _fields_ = [("Version", wintypes.ULONG), ("Flags", wintypes.DWORD), ("Reason", wintypes.LPWSTR),
                ("_rest", ctypes.c_byte * 24)]


class PowerStatus(ctypes.Structure):
    _fields_ = [("ACLineStatus", ctypes.c_byte), ("BatteryFlag", ctypes.c_byte), ("BatteryLifePercent", ctypes.c_byte),
                ("SystemStatusFlag", ctypes.c_byte), ("BatteryLifeTime", wintypes.DWORD),
                ("BatteryFullLifeTime", wintypes.DWORD)]


k32 = ctypes.WinDLL("kernel32", use_last_error=True)
k32.PowerCreateRequest.restype = wintypes.HANDLE
k32.PowerCreateRequest.argtypes = [ctypes.POINTER(ReasonContext)]
for f in (k32.PowerSetRequest, k32.PowerClearRequest):
    f.argtypes = [wintypes.HANDLE, ctypes.c_int]
    f.restype = wintypes.BOOL


def am_netzteil() -> bool:
    s = PowerStatus()
    return bool(k32.GetSystemPowerStatus(ctypes.byref(s))) and s.ACLineStatus == 1


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("stunden", nargs="?", type=float, default=8, help="Laufzeit in Stunden (Standard 8)")
    ende = time.time() + ap.parse_args().stunden * 3600
    anfrage = k32.PowerCreateRequest(ctypes.byref(ReasonContext(0, 1, "Tiptoi-Verarbeitung laeuft")))
    if not anfrage or anfrage == wintypes.HANDLE(-1).value:
        sys.exit(f"Fehler: Windows lehnt die Anfrage ab ({ctypes.get_last_error()})")
    wach = False
    while time.time() < ende:
        soll = am_netzteil()
        if soll != wach:
            schalten = k32.PowerSetRequest if soll else k32.PowerClearRequest
            ok = [bool(schalten(anfrage, art)) for art in (SYSTEM_REQUIRED, EXECUTION_REQUIRED)]
            print(time.strftime("%H:%M:%S"), "wach halten" if soll else "auf Akku: normaler Energiesparmodus", ok, flush=True)
            if all(ok):   # sonst beim nächsten Durchlauf erneut versuchen
                wach = soll
        time.sleep(15)
    print(time.strftime("%H:%M:%S"), "Zeit abgelaufen, beendet", flush=True)


if __name__ == "__main__":
    main()
