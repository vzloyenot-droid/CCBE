from PySide6.QtCore import QRunnable, QThreadPool, QObject, Signal, Slot
import traceback, sys
class WorkerSignals(QObject):
    finished = Signal()
    error = Signal(tuple)
    result = Signal(object)
    progress = Signal(int)
class Worker(QRunnable):
    def __init__(self, fn, *args, **kwargs):
        super().__init__()
        self.fn = fn
        self.args = args
        self.kwargs = kwargs
        self.signals = WorkerSignals()
    @Slot()
    def run(self):
        try:
            result = self.fn(*self.args, **self.kwargs)
        except Exception:
            traceback.print_exc()
            exctype, value = sys.exc_info()[:2]
            self.signals.error.emit((exctype, value, traceback.format_exc()))
        else:
            self.signals.result.emit(result)
        finally:
            self.signals.finished.emit()
class AsyncRunner:
    def __init__(self):
        self.threadpool = QThreadPool()
    def run(self, fn, callback=None, error_callback=None, *args, **kwargs):
        worker = Worker(fn, *args, **kwargs)
        if callback:
            worker.signals.result.connect(callback)
        if error_callback:
            worker.signals.error.connect(error_callback)
        self.threadpool.start(worker)
async_runner = AsyncRunner()
