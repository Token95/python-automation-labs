import paramiko 
import time

ssh_client=paramiko.SSHClient()
ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

ssh_client.connect(
    hostname="10.10.88.110",
    username="admin"
    password="access123"
    look_for_keys=False,
    allow_agent=False
)

shell=ssh_client.invoke_shell()

shell.send("enable\n")
time.sleep(1)

shell.send("show ip interface bried\n")
time.sleep(2)

output=shell.recv(5000)
print(output.decode())

ssh.client.close()


