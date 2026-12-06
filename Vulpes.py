from utils.banner import print_banner
from pwn import log
import time

print_banner()

p = log.progress("Conectando al servidor")

p.success("Conectado")
s = log.progress("Conectando al servidor")
s.failure("No conectado")
