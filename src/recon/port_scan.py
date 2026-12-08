import subprocess
import re
from pwn import log
import time

PURPLE      = "\033[95m"
GREEN       = "\033[92m"
RESET       = "\033[0m"

class single_ip:
  def __init__(self, ip:str, VERBOSE:bool = False, AGRESSIVE:bool = False):
    self.ip            = ip
    self.ports   = []
    self.VERBOSE      = VERBOSE
    self.AGRESSIVE   = AGRESSIVE

  def port_scan(self):
    port_progress = log.progress(f"Scanning ports on target {PURPLE}{self.ip}{RESET}")
    port_scan = subprocess.run(["rustscan", "-g", "-n", "-a", f"{self.ip}", "--ulimit", "5000"], capture_output=True,  text=True)
    match = re.search(r'\[(.*?)\]', port_scan.stdout)
    ports_content = match.group(1) # type: ignore
    self.ports = [int(p) for p in re.findall(r'\d+', ports_content)]
    port_progress.success(f"{PURPLE}{len(self.ports)}{RESET}.")
    if self.VERBOSE == True:
      for port in self.ports:
        log.info(f"{PURPLE}{port}{RESET}.")

  def version_scan(self):
    versions_progress = log.progress("Scanning services & versions")
    ports = ",".join(map(str, self.ports))
    cmd = ["nmap", "-Pn", "-sV", "-p", ports, self.ip]
    if self.AGRESSIVE == True:
      cmd[2:2] = ["-T4", "--min-rate", "1000"]
    scan = subprocess.run(cmd, capture_output=True, text=True)
    for port, service, version in re.findall(
      r'^(\d+)/\w+[ \t]+open[ \t]+(\S+)(?:[ \t]+(.+))?$', scan.stdout, re.M
    ):
      log.success(f"{PURPLE}{port}{RESET} {GREEN}{service} -> {version.strip() or 'unknown'}{RESET}")
    versions_progress.success()

class ip_range:
  def __init__(self, ip_range:str, VERBOSE:bool = False, AGRESSIVE:bool = False):
    self.ip_range         = ip_range
    self.hosts      = []
    self.ports = {}
    self.VERBOSE      = VERBOSE
    self.AGRESSIVE   = AGRESSIVE

  def host_discovery(self):
    host_progress = log.progress(f"Discovering hosts on range {PURPLE}{self.ip_range}{RESET}")
    hosts = subprocess.run(["nmap", "-sn", f"{self.ip_range}"], capture_output=True, text=True)
    for ip in range(255):
      look_for_ip = f"{re.sub(r'[0-9]/[0-9][0-9]', '', self.ip_range)}" + str(ip)
      if re.search(rf'{re.escape(look_for_ip)}(?!\d)', hosts.stdout):
        self.hosts.append(look_for_ip)
    if self.hosts is None:
      host_progress.failure(f"{PURPLE}{len(self.hosts)}{RESET} hosts found.")
    else:
      host_progress.success(f"{PURPLE}{len(self.hosts)}{RESET} hosts found.")
      if self.VERBOSE == True:
        for host in self.hosts:
          log.info(f"{PURPLE}{host}{RESET}")

  def port_scan(self):
    for host in self.hosts:
      port_progress = log.progress(f"Scanning ports on target {PURPLE}{host}{RESET}")
      port_scan = subprocess.run(["rustscan", "-g", "-n", "-a", f"{host}", "--ulimit", "5000"], capture_output=True, text=True)
      match = re.search(r'\[(.*?)\]', port_scan.stdout)
      if not match:
        port_progress.failure("No open ports found")
        continue
      ports = [int(p) for p in re.findall(r'\d+', match.group(1))]
      self.ports[host] = ports
      port_progress.success(f"{PURPLE}{len(ports)}{RESET}.")
      if self.VERBOSE == True:
        for port in ports:
          log.info(f"{PURPLE}{port}{RESET}")

  def version_scan(self):
    versions_progress = log.progress("Scanning services & versions")
    for host, ports in self.ports.items():
      if not ports:
        continue
      log.info(f"Host {PURPLE}{host}{RESET}")
      cmd = ["nmap", "-Pn", "-sV", "-p", ",".join(map(str, ports)), host]
      if self.AGRESSIVE == True:
        cmd[2:2] = ["-T4", "--min-rate", "1000"]
      scan = subprocess.run(cmd, capture_output=True, text=True)
      for port, service, version in re.findall(
        r'^(\d+)/\w+[ \t]+open[ \t]+(\S+)(?:[ \t]+(.+))?$', scan.stdout, re.M
      ):
        log.success(f"{PURPLE}{port}{RESET} {GREEN}{service} -> {version.strip() or 'unknown'}{RESET}")
    versions_progress.success()
