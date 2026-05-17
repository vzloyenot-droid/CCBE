import json
import os
from PySide6.QtCore import QObject, Signal
from .app_state import app_state
class LocalizationManager(QObject):
    _instance = None
    language_changed = Signal()
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(LocalizationManager, cls).__new__(cls)
            cls._instance._init_manager()
        return cls._instance
    def _init_manager(self):
        QObject.__init__(self)
        self.translations = {}
        self.base_dir = os.path.join(os.path.dirname(__file__), '..', 'locales')
        self.load_language(app_state.current_language)
        app_state.language_changed.connect(self.load_language)
    def load_language(self, lang_code):
        file_path = os.path.join(self.base_dir, f"{lang_code}.json")
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                self.translations = json.load(f)
        except Exception:
            self.translations = {}
        self.language_changed.emit()
    def get(self, key, default=None):
        keys = key.split('.')
        val = self.translations
        for k in keys:
            if isinstance(val, dict) and k in val:
                val = val[k]
            else:
                return default or key
        return val

locales = LocalizationManager()
def tr(key, default=None):
    return locales.get(key, default)
