# Bitcoin Miner Suite

Two educational Bitcoin mining implementations:

## 1. Simple CPU Miner (`bitcoin_miner.py`)

A pure Python proof-of-work mining implementation. Demonstrates the mining concept without external dependencies.

**Features:**
- Single-threaded CPU mining
- Adjustable difficulty level
- Shows hash calculations and nonce values
- No external dependencies

**Run:**
```bash
python3 bitcoin_miner.py
```

**Output:**
- Mines 3 blocks with difficulty 4
- Shows hash, nonce, and time per block
- Takes ~1 second per block

**Customize:**
```python
miner = SimpleBitcoinMiner(difficulty=5)  # Increase difficulty
miner.mine_block("Your data here")
```

---

## 2. Pool Miner (`pool_miner.py`)

Stratum protocol mining pool client. Connects to real mining pools.

**Features:**
- Stratum protocol support
- Connect to mining pools (mining.bitcoin.com, slushpool.com, etc.)
- Submit shares for rewards
- Multiple worker support

**Setup:**

1. Get a wallet address (e.g., Bitcoin wallet)
2. Choose a mining pool with low fees (~1-2%)
3. Create a worker username: `your_wallet.worker1`

**Popular Pools:**
- **mining.bitcoin.com** - Bitcoin.com's pool (3333, 1024)
- **slushpool.com** - Established pool (3333)
- **f2pool.com** - Large multi-coin pool (3333, 6688)

**Run:**
```python
from pool_miner import StratumMiner

miner = StratumMiner(
    pool_url="mining.bitcoin.com",
    pool_port=3333,
    username="your_wallet.worker1",
    password="x"
)
miner.mine(duration=3600)  # Mine for 1 hour
```

---

## ⚠️ Important Notes

**CPU Mining Reality:**
- Modern Bitcoin mining requires ASIC hardware (1000s of times faster than CPU)
- CPU mining will NOT be profitable on Bitcoin mainnet
- Hashrate: ~1-2 MH/s on modern CPU vs 100+ TH/s for WhatsMiner ASIC

**Better Alternatives:**
1. **Testnet Mining** - Mine Bitcoin testnet for learning (no value, no cost)
2. **Altcoins** - Mine coins designed for CPU (Monero, RandomX)
3. **GPU Mining** - More efficient than CPU (older coins like Ravencoin)

**Pool Mining Costs:**
- Pool fees: 0.5-2% of earnings
- Network difficulty changes every 2 weeks
- Transaction fees: ~$1-10 per withdrawal

---

## Code Tips

**Increase Difficulty (slower mining):**
```python
miner = SimpleBitcoinMiner(difficulty=6)
```

**Multi-threaded Mining:**
Add threading to `bitcoin_miner.py` for faster mining on multi-core CPUs.

**Connect to Real Pool:**
Update `pool_miner.py` with valid credentials and call `miner.mine()`.

---

## Educational Purpose

These miners teach:
- How proof-of-work consensus works
- Hash functions and difficulty targeting
- Mining pool architecture
- Stratum protocol basics

Not recommended for actual profit mining on mainnet.
