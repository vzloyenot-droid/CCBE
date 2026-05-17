from PySide6.QtCore import QObject, Signal

class AppState(QObject):
    project_changed = Signal(str)
    role_changed = Signal(str)
    user_changed = Signal(dict)
    language_changed = Signal(str)

    _instance = None
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(AppState, cls).__new__(cls)
            cls._instance._init_state()
        return cls._instance
    def _init_state(self):
        QObject.__init__(self)
        self.current_project_id = None
        self.current_role = None
        self.current_user = None
        self.current_language = "ru"
        self.is_admin_in_mod_mode = False
        self.viewed_mod_id = None
    def set_project(self, project_id: str):
        if self.current_project_id != project_id:
            self.current_project_id = project_id
            self.project_changed.emit(project_id)
    def set_language(self, lang_code: str):
        if self.current_language != lang_code:
            self.current_language = lang_code
            self.language_changed.emit(lang_code)
    def set_user(self, user_info: dict, role: str):
        self.current_user = user_info
        self.current_role = role
        self.is_admin_in_mod_mode = False
        self.viewed_mod_id = None
        self.user_changed.emit(user_info)
        self.role_changed.emit(role)

app_state = AppState()
