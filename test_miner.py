#!/usr/bin/env python3
"""Test different difficulty levels"""

import sys
sys.path.insert(0, "c:/Users/b2551/Downloads/youtube gen")

from bitcoin_miner import SimpleBitcoinMiner
import time

print("\n[*] Testing Bitcoin Miner with Different Difficulties")
print("=" * 50)

for difficulty in [2, 3, 4]:
    miner = SimpleBitcoinMiner(difficulty=difficulty)
    print(f"\nDifficulty {difficulty} (target: {'0' * difficulty}...)")
    
    start = time.time()
    block = miner.mine_block(f"Test block difficulty {difficulty}")
    elapsed = time.time() - start
    
    # Verify the hash is valid
    assert block["hash"][:difficulty] == "0" * difficulty, "Hash validation failed!"
    print(f"[+] Hash validation: PASS")

print("\n" + "=" * 50)
print("[+] All difficulty levels work correctly!")
