import argparse
from utils.banner import print_banner
from src.recon.port_scan import single_ip, ip_range
from pwn import log

def parse_args():
  parser = argparse.ArgumentParser(
    prog="Vulpes",
    description = "Vulpes - Automated initial scanner",
    epilog = "\033[91mOnly use Vulpes on systems you own or have explicit permission to test.\033[0m",
    formatter_class = argparse.RawDescriptionHelpFormatter,
    usage = "Vulpes.py [args] target IP"
  )
  parser.add_argument("-v", "--verbose", help = "Verbose mode", action = "store_true")
  parser.add_argument("-a", "--agressive", help = "Agressive & noisy mode", action = "store_true")
  parser.add_argument("-b", "--bruteforce", help = "Bruteforce service", metavar = "SERVICE")
  parser.add_argument("-s", "--shell", help = "Personalized and upgraded TTY shell.", action = "store_true")
  parser.add_argument("-d", "--discovery", help = "Execute only host discovery (only valid with -r)", action = "store_true")
  target_group = parser.add_mutually_exclusive_group(required=True)
  target_group.add_argument("-t", "--target", metavar="IP", help="single target IP")
  target_group.add_argument("-r", "--range", metavar="CIDR", help="IP range, e.g. 192.168.1.0/24")
  return parser.parse_args()

if __name__ == "__main__":
  args = parse_args()
  print_banner()
  if args.verbose:
    log.info("Verbose mode enabled.")
  if args.agressive:
    log.info("Agressive mode enabled. (Noisier mode).")
  if args.bruteforce:
    log.warning("Do \033[91mNOT\033[0m use this mode against real targets.")
  if args.range:
    range = ip_range(args.range, args.verbose, args.agressive)
    if not args.discovery:
      range.host_discovery()
      range.port_scan()
      range.version_scan()
    else:
      range.host_discovery()
  if args.target:
    target = single_ip(args.target, args.verbose, args.agressive)
    target.port_scan()
    target.version_scan()

