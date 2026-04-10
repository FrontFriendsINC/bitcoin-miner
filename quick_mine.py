#!/usr/bin/env python3
"""
Quick-start Bitcoin miner
Run: python3 quick_mine.py
"""

from pool_miner import StratumMiner

WALLET = "bc1q5p5d8d6e43cn3eedphquagn84tdy4smvx8vrrv"

# Choose one:
TESTNET = True  # Set to False for mainnet (not recommended on CPU)
DURATION = 3600  # Mine for 1 hour

if TESTNET:
    print("[*] Starting TESTNET mining (free, no real value)")
    print(f"[*] Wallet: {WALLET}")
    miner = StratumMiner(
        pool_url="testnet.mining.bitcoin.com",
        pool_port=3333,
        username=f"{WALLET}.testnet"
    )
else:
    print("[!] WARNING: Mainnet mining with CPU won't be profitable")
    print(f"[*] Wallet: {WALLET}")
    miner = StratumMiner(
        pool_url="mining.bitcoin.com",
        pool_port=3333,
        username=f"{WALLET}.cpu"
    )

print(f"[*] Duration: {DURATION//3600} hour(s)")
print("[*] Mining will start below...\n")

try:
    miner.mine(duration=DURATION)
except KeyboardInterrupt:
    print("\n[*] Mining stopped")
