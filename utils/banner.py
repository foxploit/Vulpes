import pyfiglet

RESET = "\033[0m"

colors = {
    "V": "\033[38;5;208m",  # orange
    "U": "\033[91m",        # red
    "L": "\033[38;5;213m",  # pink
    "P": "\033[95m",        # PURPLE
    "E": "\033[94m",        # blue
    "S": "\033[92m",        # green
}

def print_banner():
  print()
  palabra = "VULPES"
  f = pyfiglet.Figlet(font="ansi_shadow")

  letras = [f.renderText(letra).rstrip("\n").split("\n") for letra in palabra]

  num_filas = len(letras[0])
  for fila in range(num_filas):
    linea = " "
    for i, letra in enumerate(palabra):
      trozo = letras[i][fila]
      linea += colors[letra] + trozo + RESET
    print(linea)

  print("                 \033[95mdesigned by foxploit\033[0m\n")
