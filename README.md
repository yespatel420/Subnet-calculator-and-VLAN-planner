# Subnet Calculator and VLAN Planner

A command-line tool that takes a network (like 10.0.0.0/16) and a list of
departments with host counts, then plans the subnets using VLSM, assigning
each department a subnet, gateway, usable range and VLAN ID.

## Why I built this
I'm studying networking and learning Python on the side. I wanted a tool that
automates the subnetting I'd normally do by hand, and to understand how it works
under the hood.

## Features
- Sizes each subnet to the smallest prefix that fits the host count
- Allocates largest departments first so subnets align with no gaps (VLSM)
- Assigns gateways and VLAN IDs (10, 20, 30...)
- Validates input and warns if departments don't fit in the network

## How to run
Requires Python 3. No extra packages needed.

```
python3 planner.py
```

## Example output

```
VLAN   Department       Hosts  Subnet             Gateway         Usable range
------------------------------------------------------------------------------------------
10     Guest WiFi          500  10.20.0.0/23       10.20.0.1      10.20.0.2 - 10.20.1.254
20     Medical Devices     300  10.20.2.0/23       10.20.2.1      10.20.2.2 - 10.20.3.254
30     Emergency           180  10.20.4.0/24       10.20.4.1      10.20.4.2 - 10.20.4.254
40     Nursing Stations    150  10.20.5.0/24       10.20.5.1      10.20.5.2 - 10.20.5.254
50     Administration       90  10.20.6.0/25       10.20.6.1      10.20.6.2 - 10.20.6.126
60     ICU                  60  10.20.6.128/26     10.20.6.129    10.20.6.130 - 10.20.6.190
70     Radiology            40  10.20.6.192/26     10.20.6.193    10.20.6.194 - 10.20.6.254
80     Servers              30  10.20.7.0/27       10.20.7.1      10.20.7.2 - 10.20.7.30
90     Pharmacy             25  10.20.7.32/27      10.20.7.33     10.20.7.34 - 10.20.7.62
------------------------------------------------------------------------------------------
```

## What I learned
- Python basics: functions, loops, lists, dictionaries, input handling
- Error handling with try/except
- Python's built-in ipaddress module