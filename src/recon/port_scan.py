import subprocess
import re
from pwn import log


class single_ip:
  def __init__(self, ip:str):
    self.ip           = ip
    self.ports  = []

  def port_scan(self):
    pass
    # TODO

  def version_scan(self):
    pass
    # TODO

  def scripts_scan(self):
    pass
    # TODO

class ip_range:
  def __init__(self, ip_range:str):
    self.ip_range         = ip_range
    self.hosts      = []
    self.ports = {}

  def host_discovery(self):
    p = log.progress(f"Discovering hosts on range \033[95m{self.ip_range}\033[0m")
    hosts = subprocess.run(["nmap", "-sn", f"{self.ip_range}"], capture_output=True, text=True)
    # log.success(f"Discovered hosts on range  \033[95m{self.ip_range}\033[0m:")
    for ip in range(255):
      look_for_ip = f"{re.sub(r'[0-9]/[0-9][0-9]', '', self.ip_range)}" + str(ip)
      if look_for_ip in hosts.stdout:
        self.hosts.append(look_for_ip)
    if self.hosts is None:
      log.failure(f"No hosts were discovered on range \033[95m{self.ip_range}\033[0m")
    else:
      log.success(f"Discovered hosts on range  \033[95m{self.ip_range}\033[0m:")
      i = 0
      for host in self.hosts:
        i += 1
        branch = "├──"
        if len(self.hosts) == i:
          branch = "└──"
        print(f"\033[1m\033[32m {branch} \033[0m \033[95m{host}\033[0m")

    # TODO

  def port_scan(self):
    pass
    # TODO

  def version_scan(self):
    pass
    # TODO

  def scripts_scan(self):
    pass
    # TODO

# TEST iprange = ip_range("192.168.1.0/24")
# TEST iprange.host_discovery()
