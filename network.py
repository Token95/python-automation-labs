"""
Run a show command on a Cisco lab device over SSH.

The device address and login are never stored in this file. Set LAB_HOST and
LAB_USER, or answer the prompts. The password is always prompted for unless
LAB_PASSWORD is set.

The device's SSH host key must already be in your known_hosts file. Connect
once with "ssh <user>@<host>" and check the fingerprint to add it.
"""

import os
import time
from getpass import getpass

import paramiko


def read_until_idle(shell, idle_seconds=2, max_seconds=30):
    """Collect output until the device has been quiet for idle_seconds."""
    chunks = []
    start = last_data = time.monotonic()
    while time.monotonic() - last_data < idle_seconds:
        if time.monotonic() - start > max_seconds:
            break
        if shell.recv_ready():
            chunks.append(shell.recv(65535))
            last_data = time.monotonic()
        else:
            time.sleep(0.1)
    return b"".join(chunks).decode(errors="replace")


def main():
    host = os.environ.get("LAB_HOST") or input("Device IP or hostname: ").strip()
    username = os.environ.get("LAB_USER") or input("Username: ").strip()
    password = os.environ.get("LAB_PASSWORD") or getpass("Password: ")

    ssh_client = paramiko.SSHClient()
    ssh_client.load_system_host_keys()
    ssh_client.set_missing_host_key_policy(paramiko.RejectPolicy())

    try:
        ssh_client.connect(
            hostname=host,
            username=username,
            password=password,
            look_for_keys=False,
            allow_agent=False,
            timeout=10,
        )
        shell = ssh_client.invoke_shell()
        shell.send("terminal length 0\n")
        shell.send("show ip interface brief\n")
        print(read_until_idle(shell))
    except (paramiko.SSHException, OSError) as error:
        raise SystemExit(f"Connection to {host} failed: {error}")
    finally:
        ssh_client.close()


if __name__ == "__main__":
    main()
