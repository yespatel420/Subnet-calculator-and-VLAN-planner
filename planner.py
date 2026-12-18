import ipaddress


def prefix_for_hosts(hosts):
    prefix = 32
    while (2 ** (32 - prefix )) - 2 < hosts:
        prefix = prefix - 1
    return prefix

def get_base_network():
    """ keep asking untill the user enters a valid network address """
    while True:
        text = input('Please enter a base network Address: ')
        try:
            return ipaddress.ip_network(text, strict=False)
        except ValueError:
            print('Invalid Network Address. Try something like (10.0.0.0/16)')


def get_departments():
    """ Ask for department one at a time until the user entera a black name."""""
    departments = []
    print('Enter name of department. Press enter to finish.')


    while True:
        name = input('Department Name: ').strip()
        if name == '':
            break

        while True:
            try:
                hosts = int(input(f'How many hosts in {name}? '))
            except ValueError:
                print('Please enter a whole number like 50.')
                continue
            if hosts < 1:
                print(' Hosts must be at least 1.')
                continue
            break


        departments.append({'name': name, 'hosts': hosts})
    return departments

    
network_base = get_base_network()
departments = get_departments()
sorted_depts = sorted(departments, key=lambda d: d['hosts'], reverse=True)

        

next_address = network_base.network_address   # starts at 10.0.0.0
Vlan_ID = 10

print (f"{'VLAN':<6} {'Department':<16} {'Hosts':<6} {'Subnet':<18} {'Gateway':<15} {'Usable range'}")
print ("-" *90)

for dept in sorted_depts:
    prefix = prefix_for_hosts(dept['hosts'])

    if prefix < network_base.prefixlen:
        print(f"Error: {dept['name']} needs a /{prefix}, which is larger than the {network_base}")
        break
    subnet = ipaddress.ip_network(f"{next_address}/{prefix}")

    if subnet.broadcast_address > network_base.broadcast_address:
        print(f"Error: Not enough space left in the {network_base} for the {dept['name']}")
        break
    gateway = subnet.network_address + 1 
    first_host = gateway + 1
    last_host = subnet.broadcast_address - 1



    print (f"{Vlan_ID: <6} {dept['name']:<16} {dept['hosts']:>6}  {str(subnet):<18} {str(gateway): <15}{first_host} - {last_host}")

    next_address = subnet.broadcast_address + 1 # the next subnet starts after this one
    Vlan_ID = Vlan_ID + 10


print("-" * 90)