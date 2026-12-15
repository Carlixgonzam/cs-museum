import os
import secrets
import socket
from pathlib import Path

import qrcode
import uvicorn
from dotenv import load_dotenv

from .transcribe import setup_problem

ROOT = Path(__file__).resolve().parents[2]
PORT = int(os.environ.get("MATH_MUSEUM_PORT", "8000"))


def load_access_key() -> str:
    env_file = ROOT / ".env"
    load_dotenv(env_file)
    key = os.environ.get("MATH_MUSEUM_KEY")
    if not key:
        key = secrets.token_urlsafe(9)
        with env_file.open("a", encoding="utf-8") as f:
            f.write(f"MATH_MUSEUM_KEY={key}\n")
    return key


def local_ip() -> str:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(("10.255.255.255", 1))
            return s.getsockname()[0]
        except OSError:
            return "127.0.0.1"


def main() -> None:
    key = load_access_key()
    problem = setup_problem()
    if problem:
        print(f"{problem} Mientras tanto, las transcripciones van a fallar.\n")

    link = f"http://{local_ip()}:{PORT}/?key={key}"
    qr = qrcode.QRCode(border=1)
    qr.add_data(link)
    qr.print_ascii(invert=True)
    print(f"\nEn este computador: http://localhost:{PORT}")
    print(f"En el celular, con la misma red wifi: {link}\n")

    from .app import create_app

    uvicorn.run(create_app(key), host="0.0.0.0", port=PORT, log_level="warning")
