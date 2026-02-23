from pynput import mouse, keyboard
import threading


class WaitAction:
    def __init__(self, class_method):
        self.class_method = class_method
        self._triggered = False
        self._lock = threading.Lock()
        self._listeners = []

    def _on_event(self, *args, **kwargs):
        with self._lock:
            if self._triggered:
                return
            self._triggered = True

        self._stop_listeners()
        self.class_method()

    def _stop_listeners(self):
        for listener in self._listeners:
            listener.stop()
        self._listeners = []

    def reset(self):
        self._triggered = False
        self._listeners = []

        listener_mouse = mouse.Listener(
            on_move=self._on_event,
            on_click=self._on_event,
            on_scroll=self._on_event
        )
        listener_keyboard = keyboard.Listener(
            on_press=self._on_event,
            on_release=self._on_event,
        )

        self._listeners = [listener_mouse, listener_keyboard]
        listener_mouse.start()
        listener_keyboard.start()

    def monitoring(self):
        self.reset()  # Reusa a mesma lógica
        # Mantém a thread principal viva
        for listener in self._listeners:
            listener.join()