"""Vergleicht Preise mit dem letzten Stand und löst Desktop-Benachrichtigungen aus."""

from __future__ import annotations

try:
    from plyer import notification
    HAS_PLYER = True
except ImportError:
    HAS_PLYER = False


def send_notification(title: str, message: str) -> None:
    print(f"[ALARM] {title}: {message}")
    if HAS_PLYER:
        try:
            notification.notify(title=title, message=message, timeout=10)
        except Exception as e:
            print(f"Benachrichtigung fehlgeschlagen: {e}")
    else:
        print("(plyer nicht installiert -> keine Desktop-Benachrichtigung. 'pip install plyer')")


def check_changes(name: str, current_price: float, state: dict, threshold: float) -> float | None:
    """Vergleicht aktuellen Preis mit dem letzten gespeicherten Preis.

    Löst bei Überschreitung der Schwelle eine Benachrichtigung aus und aktualisiert
    den State. Gibt die berechnete prozentuale Änderung zurück (oder None, wenn
    noch kein vorheriger Preis bekannt war)."""
    prev_price = state.get(name)
    change_percent = None
    if prev_price is not None and prev_price > 0:
        change_percent = ((current_price - prev_price) / prev_price) * 100
        if abs(change_percent) >= threshold:
            direction = "gestiegen" if change_percent > 0 else "gefallen"
            send_notification(
                f"{name}: {direction} um {change_percent:.2f}%",
                f"Neuer Preis: {current_price:.2f} (vorher: {prev_price:.2f})",
            )
    state[name] = current_price
    return change_percent
