# 🔒 PC Blocker

Aplicativo que monitora o teclado e mouse do PC e exibe uma tela de bloqueio caso alguém mexa nos periféricos. Útil para proteger seu computador durante automações ou ausências rápidas.

## ✨ Como funciona

1. O app fica em **standby** monitorando qualquer atividade de teclado ou mouse
2. Ao detectar uma ação, exibe uma **tela de bloqueio fullscreen**
3. O usuário tem **10 segundos** para digitar a senha
   - ✅ **Senha correta** → encerra o app e libera o PC
   - ⏱️ **Timeout (10s)** → esconde a tela e volta ao standby

```
Standby (monitorando)
    └── evento detectado → tela de bloqueio
            ├── senha correta  → encerra o programa
            └── 10s sem senha  → volta ao standby
```

---

## 📋 Pré-requisitos

- Python 3.8+
- pip

---

## 🚀 Instalação

**1. Clone o repositório**
```bash
git clone https://github.com/seu-usuario/pc-blocker.git
cd pc-blocker
```

**2. Crie e ative um ambiente virtual**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate
```

**3. Instale as dependências**
```bash
pip install -r requirements.txt
```

**4. Configure a senha**

Crie um arquivo `.env` na raiz do projeto:
```env
PASSWORD=sua_senha_aqui
```

---

## 🖼️ Imagem personalizada (opcional)

Coloque uma imagem na pasta `image/` com o nome `img.gif` para exibir na tela de bloqueio.

```
pc-blocker/
├── image/
│   └── img.gif   ← sua imagem aqui
├── app.py
├── block_pc.py
├── wait_action.py
├── .env
└── requirements.txt
```

Caso não tenha imagem, o app funciona normalmente sem ela.

---

## ▶️ Executando

```bash
python app.py
```

O terminal exibirá:
```
Voltando ao standby...   ← monitorando
Voltando ao standby...   ← timeout, reiniciou
Senha correta. Encerrando...  ← desbloqueado
```

---

## ⏰ Execução agendada (opcional)

Para ativar o bloqueio em um horário específico, edite o `app.py`:

```python
if __name__ == '__main__':
    app = App()
    schedule_block(app.execute, "14:00:00")  # Ativa às 14h
```

---

## 📦 Dependências

| Pacote | Uso |
|--------|-----|
| `tkinter` | Interface gráfica da tela de bloqueio |
| `Pillow` | Carregamento da imagem meme |
| `pynput` | Monitoramento de teclado e mouse |
| `python-dotenv` | Leitura da senha pelo `.env` |
| `schedule` | Agendamento opcional do bloqueio |

Instale todas com:
```bash
pip install Pillow pynput python-dotenv schedule
```

---

## 🔐 Segurança

- Nunca suba o arquivo `.env` para o repositório
- Adicione `.env` ao seu `.gitignore`:

```gitignore
.env
venv/
__pycache__/
*.pyc
```

---

## 📁 Estrutura do projeto

```
pc-blocker/
├── app.py          # Ponto de entrada, orquestra o app
├── block_pc.py     # Tela de bloqueio com tkinter
├── wait_action.py  # Monitoramento de periféricos com pynput
├── image/
│   └── img.gif     # Imagem opcional para a tela
├── .env            # Senha (não subir no git!)
├── .gitignore
└── requirements.txt
```