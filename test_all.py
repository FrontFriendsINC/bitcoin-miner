#!/usr/bin/env python3
"""
Comprehensive test suite for Bitcoin miners
Verifies functionality, edge cases, and error handling
"""

import sys
sys.path.insert(0, ".")

from bitcoin_miner import SimpleBitcoinMiner
from pool_miner import StratumMiner
import time

def test_bitcoin_miner():
    """Test SimpleBitcoinMiner"""
    print("\n" + "=" * 60)
    print("TESTING SimpleBitcoinMiner")
    print("=" * 60)

    # Test 1: Basic mining
    print("\n[TEST 1] Basic mining with difficulty 3")
    miner = SimpleBitcoinMiner(difficulty=3)
    block = miner.mine_block("test data")
    assert block["hash"][:3] == "000", "Invalid hash format"
    assert block["nonce"] > 0, "Nonce should be positive"
    print("[PASS] Block mined successfully with valid hash")

    # Test 2: Multiple blocks
    print("\n[TEST 2] Multiple sequential blocks")
    miner = SimpleBitcoinMiner(difficulty=2)
    block1 = miner.mine_block("Block 1")
    block2 = miner.mine_block("Block 2", previous_hash=block1["hash"])
    assert block1["nonce"] != block2["nonce"], "Nonces should be different"
    assert miner.mined_blocks == 2, "Block count incorrect"
    print(f"[PASS] Mined 2 blocks independently, block count={miner.mined_blocks}")

    # Test 3: Difficulty validation
    print("\n[TEST 3] Difficulty validation")
    try:
        bad_miner = SimpleBitcoinMiner(difficulty=0)
        print("[FAIL] Should reject difficulty 0")
        return False
    except ValueError:
        print("[PASS] Difficulty validation working")

    # Test 4: Nonce isolation
    print("\n[TEST 4] Nonce state isolation")
    miner = SimpleBitcoinMiner(difficulty=2)
    nonces = []
    for i in range(3):
        block = miner.mine_block(f"Block {i}")
        nonces.append(block["nonce"])
    assert len(set(nonces)) == 3, "Nonces should be unique"
    print(f"[PASS] All 3 blocks have unique nonces: {nonces}")

    # Test 5: Hash validation
    print("\n[TEST 5] Hash calculation integrity")
    miner = SimpleBitcoinMiner(difficulty=2)
    block = miner.mine_block("integrity test")
    recalc_hash = miner.calculate_hash({
        "timestamp": block["timestamp"],
        "data": block["data"],
        "previous_hash": block["previous_hash"],
        "nonce": block["nonce"]
    })
    assert recalc_hash == block["hash"], "Hash mismatch"
    print(f"[PASS] Hash recalculation verified")

    return True


def test_pool_miner():
    """Test StratumMiner"""
    print("\n" + "=" * 60)
    print("TESTING StratumMiner (Pool Mining)")
    print("=" * 60)

    # Test 1: Initialization
    print("\n[TEST 1] StratumMiner initialization")
    miner = StratumMiner("mining.bitcoin.com", 3333, "test_user")
    assert miner.pool_url == "mining.bitcoin.com"
    assert miner.pool_port == 3333
    assert miner.username == "test_user"
    assert miner.shares_found == 0
    assert miner.running == False
    print("[PASS] StratumMiner initialized with correct values")

    # Test 2: Validation - empty pool URL
    print("\n[TEST 2] Validation - empty pool URL")
    try:
        bad_miner = StratumMiner("", 3333, "user")
        print("[FAIL] Should reject empty pool URL")
        return False
    except ValueError:
        print("[PASS] Empty pool URL rejected")

    # Test 3: Validation - invalid port
    print("\n[TEST 3] Validation - invalid port")
    try:
        bad_miner = StratumMiner("pool.com", 99999, "user")
        print("[FAIL] Should reject port > 65535")
        return False
    except ValueError as e:
        print(f"[PASS] Invalid port rejected: {e}")

    # Test 4: Validation - empty username
    print("\n[TEST 4] Validation - empty username")
    try:
        bad_miner = StratumMiner("pool.com", 3333, "")
        print("[FAIL] Should reject empty username")
        return False
    except ValueError:
        print("[PASS] Empty username rejected")

    # Test 5: Valid configurations
    print("\n[TEST 5] Valid pool configurations")
    valid_pools = [
        ("mining.bitcoin.com", 3333, "1A2B3C.worker1"),
        ("stratum.slushpool.com", 3333, "username.worker1"),
        ("f2pool.com", 3333, "wallet.address"),
    ]
    for pool_url, port, username in valid_pools:
        miner = StratumMiner(pool_url, port, username)
        assert miner.pool_url == pool_url
        assert miner.pool_port == port
        assert miner.username == username
    print(f"[PASS] All {len(valid_pools)} pool configurations valid")

    return True


def main():
    print("\n" + "=" * 60)
    print("Bitcoin Miner Comprehensive Test Suite")
    print("=" * 60)

    start_time = time.time()

    # Run tests
    bitcoin_ok = test_bitcoin_miner()
    pool_ok = test_pool_miner()

    elapsed = time.time() - start_time

    # Summary
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    print(f"SimpleBitcoinMiner:  {'PASS' if bitcoin_ok else 'FAIL'}")
    print(f"StratumMiner:        {'PASS' if pool_ok else 'FAIL'}")
    print(f"Total time:         {elapsed:.2f}s")
    print("=" * 60)

    if bitcoin_ok and pool_ok:
        print("\n[+] All tests passed!")
        return 0
    else:
        print("\n[-] Some tests failed")
        return 1


if __name__ == "__main__":
    sys.exit(main())
