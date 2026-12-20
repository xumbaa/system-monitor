import time
import psutil
import os
import platform
import socket
 
while True:
    # PC system monitoring
    cpu_pc = psutil.cpu_percent(interval=0.5)
    ram = psutil.virtual_memory().percent
    disco = psutil.disk_usage("C:\\")
    uptime = time.time() - psutil.boot_time()
    process = len(psutil.pids())
    interfaces = psutil.net_if_addrs()

    # Uptime calculation
    horas = uptime // 3600
    minutos = uptime % 3600 // 60

    # Clean the screen of the terminal to each update 
    os.system("cls" if os.name == "nt" else "clear")

    # Prints of the system monitor
    print("=====================SYSTEM MONITORING=====================\n")
    print(f"CPU Usage: {cpu_pc}%")
    print(f"RAM Usage: {ram}%")
    print(f"Disk Usage: {disco.percent}%")
    print(f"Platform: {platform.system()}")
    print(f"Uptime: {int(horas)}h:{int(minutos)}min")
    print(f"Process: {process}")

    print("\n=====================NETWORK INTERFACES=====================\n")
    for nome, enderecos in interfaces.items():
        print(f"-----{nome}-----")
        for endereco in enderecos:
            if endereco.family == socket.AF_INET:
                print(f"IPv4: {endereco.address}")

    time.sleep(0.5
               )
