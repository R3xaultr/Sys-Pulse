import psutil

BANNER = r"""
  ______   ______  ____  _   _ _     ____  _____ 

 / ___\ \ / / ___||  _ \| | | | |   / ___|| ____|
 \___ \\ V /\___ \| |_) | | | | |   \___ \|  _|  
  ___) || |  ___) |  __/| |_| | |___ ___) | |___ 

 |____/ |_| |____/|_|    \___/|_____|____/|_____|

     Live Network & Process Monitor | by R3xaul
=====================================================
"""
SAFE_PREFIXES = ("127.", "192.168.", "10.", "172.")

def scan_connections():
    for conn in psutil.net_connections(kind="inet"):
        if conn.status == "ESTABLISHED" and conn.raddr:
            try:
                proc_name = psutil.Process(conn.pid).name() if conn.pid else "Sistem"
            except Exception:
                proc_name = "Gizli/Yetkisiz"

            remote_ip = conn.raddr.ip
            remote_port = conn.raddr.port

            if not remote_ip.startswith(SAFE_PREFIXES):
                print(f"[Dış Bağlantı] {proc_name} (PID: {conn.pid}) -> {remote_ip}:{remote_port}")
            else:
                print(f"[Yerel Ağ]      {proc_name} (PID: {conn.pid}) -> {remote_ip}:{remote_port}")

def main():
    print(BANNER)
    input("Eğer ağ bağlantılarını tarayıp görmek istiyorsan Enter tuşuna basın...")
    scan_connections()

if __name__ == "__main__":
    main()
