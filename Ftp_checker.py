import ftplib
import socket

def anon_login(hostname, timeout=5):
    try:
        with ftplib.FTP(timeout=timeout) as ftp:
            ftp.connect(hostname, 21)
            ftp.login('anonymous', 'anonymous')
            print(f'\n[+] {hostname} FTP Anonymous Logon Succeeded')
            return True
    except ftplib.error_perm as e:
        print(f'\n[-] {hostname} FTP Anonymous Logon Failed - Auth Required')
    except socket.timeout:
        print(f'\n[-] {hostname} Connection timed out')
    except socket.gaierror:
        print(f'\n[-] {hostname} Could not resolve hostname')
    except ConnectionRefusedError:
        print(f'\n[-] {hostname} Connection refused (FTP service may not be running)')
    except Exception as e:
        print(f'\n[-] {hostname} Error: {str(e)}')
    return False

def read_hosts_from_file(filename):
    with open(filename, 'r') as f:
        return [line.strip() for line in f if line.strip()]

def main():
    input_file = 'hosts.txt'  # File containing one IP/host per line
    try:
        hosts = read_hosts_from_file(input_file)
        print(f"Loaded {len(hosts)} hosts to check")
        
        for host in hosts:
            print(f"\nTesting {host}...")
            anon_login(host)
    except FileNotFoundError:
        print(f"Error: File '{input_file}' not found")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")

if __name__ == "__main__":
    main()
