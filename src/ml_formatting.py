import pandas as pd 

df = pd.read_csv("data/raw_packets.csv")

df["frame.len"] = pd.to_numeric(df["frame.len"], errors="coerce")
df = df.fillna(0)

#manually adding label to the processed features for model training
# with 1 being suspicious and 0 being normal traffic 
df ["label"] = 0
df.loc[df["tcp.dstport"] == 444, "label"] = 1
df.loc[df["tcp.srcport"] == 1337, "label"] = 1



features = df[[
    "frame.len",
    "ip.src",
    "ip.dst",
    "ip.proto",
    "tcp.srcport",
    "tcp.dstport",
    "udp.srcport",
    "udp.dstport",
    "label"
]]

print(df.head())

features.to_csv("data/processed_features.csv", index = False)