#!/usr/bin/env python3
"""
Bitcoin Mining Setup - Configured for your wallet
Uses Bitcoin testnet (recommended for learning)
"""

from pool_miner import StratumMiner

# YOUR WALLET ADDRESS
WALLET_ADDRESS = "bc1q5p5d8d6e43cn3eedphquagn84tdy4smvx8vrrv"

# TESTNET SETUP (Recommended - free, no real money)
print("\n" + "=" * 60)
print("Bitcoin Mining Setup")
print("=" * 60)

print("\n[1] TESTNET MINING (Free - Recommended for learning)")
print("-" * 60)
print(f"Wallet: {WALLET_ADDRESS}")
print("Pool: mining.bitcoin.com (testnet)")
print("Fee: 0% on testnet")
print("\nTestnet mining:")
print("- Uses fake Bitcoin (no real value)")
print("- Shows how mining works")
print("- Free to experiment")
print("- Rewards appear instantly")

testnet_miner = StratumMiner(
    pool_url="testnet.mining.bitcoin.com",
    pool_port=3333,
    username=f"{WALLET_ADDRESS}.testnet_worker"
)

print("\nTestnet miner configured. To start mining:")
print(">>> testnet_miner.mine(duration=3600)  # Mine for 1 hour")

print("\n\n[2] MAINNET MINING (Real Bitcoin - Not profitable on CPU)")
print("-" * 60)
print(f"Wallet: {WALLET_ADDRESS}")
print("Pool: mining.bitcoin.com (mainnet)")
print("Fee: 1.5%")
print("\nWarning:")
print("- CPU mining will earn ~0.000001 BTC/month")
print("- Pool fees (1.5%) will take most earnings")
print("- NOT RECOMMENDED without ASIC hardware")
print("- Consider testnet instead")

mainnet_miner = StratumMiner(
    pool_url="mining.bitcoin.com",
    pool_port=3333,
    username=f"{WALLET_ADDRESS}.cpu_worker"
)

print("\nMainnet miner configured. To start mining:")
print(">>> mainnet_miner.mine(duration=3600)  # Mine for 1 hour")

print("\n\n[3] ALTERNATIVES TO CPU MINING")
print("-" * 60)
print("1. Mine Monero (RandomX) - CPU profitable")
print("2. Use GPU mining - More efficient")
print("3. Mine altcoins - Easier than Bitcoin")
print("4. Use mining software like:")
print("   - XMRig (for Monero)")
print("   - GMiner (for GPU)")
print("   - Awesome Miner (pool manager)")

print("\n" + "=" * 60)
print("To start: Choose testnet (free) or mainnet (real Bitcoin)")
print("=" * 60 + "\n")
