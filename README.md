# AI-network-analyzer
## Overview

This project uses wireshark captures of network traffic to train a keras 
model to identify suspicious network activity. And then utilizes the scrapy 
api to gain traffic information from website and then detects malicious 
traffic and lists those malicious threats in a csv file. From there
the csv file lising all threats is used to create a report that can be used
to list the total number of threats and flagged IPs.

### Tools used: 
- Python
- Wireshark/Tshark
- Pandas
- Keras
- Scrapy
