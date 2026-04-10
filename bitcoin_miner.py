#!/usr/bin/env python3
"""
Simple Bitcoin Miner
Demonstrates basic proof-of-work mining concept
"""

import hashlib
import json
import time
from typing import Dict, Any

class SimpleBitcoinMiner:
    def __init__(self, difficulty: int = 4):
        """
        Initialize miner with difficulty level
        difficulty: number of leading zeros required in hash (higher = harder)
        """
        if difficulty < 1 or difficulty > 32:
            raise ValueError("Difficulty must be between 1 and 32")
        self.difficulty = difficulty
        self.mined_blocks = 0

    def calculate_hash(self, block_data: Dict[str, Any]) -> str:
        """Calculate SHA-256 hash of block data"""
        block_string = json.dumps(block_data, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

    def mine_block(self, data: str, previous_hash: str = "0" * 64) -> Dict[str, Any]:
        """
        Mine a block using proof-of-work
        Returns mined block with valid nonce
        """
        block = {
            "timestamp": time.time(),
            "data": data,
            "previous_hash": previous_hash,
            "nonce": 0
        }

        target = "0" * self.difficulty
        start_time = time.time()
        nonce = 0

        while True:
            block["nonce"] = nonce
            block_hash = self.calculate_hash(block)

            if block_hash[:self.difficulty] == target:
                elapsed = time.time() - start_time
                self.mined_blocks += 1

                block["hash"] = block_hash
                print(f"[+] Block #{self.mined_blocks} mined!")
                print(f"  Hash: {block_hash}")
                print(f"  Nonce: {nonce}")
                print(f"  Time: {elapsed:.2f}s")
                print()

                return block

            nonce += 1

            if nonce % 100000 == 0:
                print(f"  Attempts: {nonce:,} (difficulty: {self.difficulty})")

def main():
    print("=" * 50)
    print("Simple Bitcoin Miner (Educational)")
    print("=" * 50)
    print()

    # Create miner with difficulty 4 (easier for demo)
    miner = SimpleBitcoinMiner(difficulty=4)

    # Mine a few blocks
    previous_hash = "0" * 64

    for i in range(3):
        print(f"Mining block {i+1}...")
        block = miner.mine_block(
            data=f"Transaction block #{i+1}",
            previous_hash=previous_hash
        )
        previous_hash = block["hash"]

    print("=" * 50)
    print(f"Total blocks mined: {miner.mined_blocks}")
    print("=" * 50)

if __name__ == "__main__":
    main()
