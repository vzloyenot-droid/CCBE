from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import QApplication

def install_russian_hotkeys(app: QApplication, window):
    # Map Russian layout keystrokes to standard Ctrl sequences for safety
    QShortcut(QKeySequence("Ctrl+С"), window, lambda: window.focusWidget().copy() if hasattr(window.focusWidget(), 'copy') else None)
    QShortcut(QKeySequence("Ctrl+М"), window, lambda: window.focusWidget().paste() if hasattr(window.focusWidget(), 'paste') else None)
    QShortcut(QKeySequence("Ctrl+Ф"), window, lambda: window.focusWidget().selectAll() if hasattr(window.focusWidget(), 'selectAll') else None)
