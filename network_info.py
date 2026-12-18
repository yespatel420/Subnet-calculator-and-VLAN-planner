import ipaddress

user_input = input('Please enter an IP address (e.g. 10.0.0.0/16): ')
network = ipaddress.ip_network(user_input, strict=False)
# working out the first and last usable IP addresses in the subnet

#first_host = ipaddress.ip_network(user_input).network_address + 1
#last_host =  ipaddress.ip_network(user_input).broadcast_address - 1

first_host = network.network_address + 1
last_host = network.broadcast_address - 1


#print the values of the Ip address 
print(f' The network address is: {network.network_address}')
print (f' The broadcast address is: {network.broadcast_address}')
print (f' The subnet mask is: {network.netmask}')
print (f' The prefix length is: /{network.prefixlen}')
print (f' The total number of address is: {network.num_addresses}')
print (f' The total usable host range is {network.num_addresses - 2}')
print (f' the usable range of that {user_input} is {first_host} to {last_host}')
print (f' Is this a private network? {network.is_private}')