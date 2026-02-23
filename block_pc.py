import tkinter as tk
from PIL import Image, ImageTk


class BlockPC:
    def __init__(self, password, image_meme=None, on_close=None):
        self.password = password
        self.image_meme = image_meme
        self.block = True
        self.root = None
        self.on_close = on_close  # Callback chamado ao fechar
        self._timeout_id = None

    def create_screen_block(self):
        # Evita abrir múltiplas janelas se já estiver aberta
        if self.root is not None:
            # Janela já existe, só mostra novamente
            self.root.deiconify()
            self._start_countdown(10)
            return

        self.root = tk.Tk()
        self.root.attributes('-fullscreen', True)
        self.root.attributes('-topmost', True)
        self.root.configure(bg='black')
        self.root.overrideredirect(True)

        # frame = tk.Frame(self.root, bg='black')
        frame = tk.Frame(self.root, bg='black')
        frame.pack(expand=True, fill='both')

        if self.image_meme:
            try:
                img = Image.open(self.image_meme)
                img = img.resize((600, 400), Image.LANCZOS)
                self.photo = ImageTk.PhotoImage(img)
                label_img = tk.Label(frame, image=self.photo, bg='black')
                label_img.pack(pady=20)
            except Exception as e:
                print(e)

        messages = [
            "🚫 ACESSO NEGADO 🚫",
            "",
            "Este PC está em modo AUTOMAÇÃO!",
            "Não toque em nada, seu curioso!",
            " ☠️ Pode dar meia volta!"
        ]

        for msg in messages:
            label = tk.Label(
                frame, text=msg, font=('Arial', 24, 'bold'),
                fg='red' if '🚫' in msg or '☠️' in msg else 'white',
                bg='black'
            )
            label.pack(pady=5)

        # Label do countdown
        self.label_timer = tk.Label(
            frame, text="Fechando em 10s...",
            font=('Arial', 14), fg='gray', bg='black'
        )
        self.label_timer.pack(pady=5)

        tk.Label(
            frame, text='\n Digite a Senha para Desbloquear: ',
            font=('Arial', 16), fg='yellow', bg='black'
        ).pack(pady=20)

        self.entry_password = tk.Entry(frame, show='*', font=('Arial', 18), width=20)
        self.entry_password.pack(pady=10)
        self.entry_password.bind('<Return>', self.authenticated_password)

        btn = tk.Button(
            frame, text="Desbloquear",
            command=self.authenticated_password,
            font=('Arial', 14), bg='green', fg='white', padx=20, pady=10
        )
        btn.pack(pady=20)

        self.root.protocol("WM_DELETE_WINDOW", lambda: None)
        self.root.bind('<Alt-F4>', lambda e: 'break')
        self.root.bind('<Escape>', lambda e: 'break')

        self.entry_password.focus_set()

        # Inicia o countdown de 10 segundos
        self._start_countdown(10)

        self.root.mainloop()

    def _start_countdown(self, seconds):
        if seconds <= 0:
            self._close(unlocked=False)
            return

        if self.root:
            self.label_timer.config(text=f"Fechando em {seconds}s...")
            self._timeout_id = self.root.after(
                1000, self._start_countdown, seconds - 1
            )

    def _close(self, unlocked=True):
        if self._timeout_id:
            self.root.after_cancel(self._timeout_id)
            self._timeout_id = None

        if unlocked:
            if self.on_close:
                self.on_close(unlocked)  # Encerra o programa
        else:
            self.root.withdraw()  # Esconde a janela
            self.entry_password.delete(0, tk.END)  # Limpa o campo de senha
            if self.on_close:
                self.on_close(unlocked)  # Volta ao standby

    def authenticated_password(self, event=None):
        if self.entry_password.get() == self.password:
            self._close(unlocked=True)
        else:
            self.entry_password.delete(0, tk.END)
            self.root.configure(bg='red')
            self.root.after(200, lambda: self.root.configure(bg='black'))

    def blocking(self):
        self.create_screen_block()