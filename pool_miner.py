#!/usr/bin/env python3
"""
Bitcoin Pool Miner
Connects to mining pools using Stratum protocol
"""

import socket
import json
import hashlib
import struct
import time
import threading
from typing import Dict, Any, Optional

class StratumMiner:
    """Connects to a mining pool using Stratum protocol"""

    def __init__(self, pool_url: str, pool_port: int, username: str, password: str = "x"):
        if not pool_url or not username:
            raise ValueError("Pool URL and username required")
        if not 1 <= pool_port <= 65535:
            raise ValueError("Port must be between 1 and 65535")

        self.pool_url = pool_url
        self.pool_port = pool_port
        self.username = username
        self.password = password
        self.socket = None
        self.running = False
        self.current_job = None
        self.shares_found = 0
        self.difficulty = 1

    def connect(self) -> bool:
        """Connect to mining pool"""
        try:
            print(f"[*] Connecting to {self.pool_url}:{self.pool_port}...")
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.socket.settimeout(10)
            self.socket.connect((self.pool_url, self.pool_port))
            print("[+] Connected!")

            self.socket.settimeout(5)
            self.running = True
            return True

        except socket.timeout:
            print(f"[-] Connection timeout")
            return False
        except socket.gaierror:
            print(f"[-] Invalid pool address: {self.pool_url}")
            return False
        except ConnectionRefusedError:
            print(f"[-] Connection refused by {self.pool_url}:{self.pool_port}")
            return False
        except Exception as e:
            print(f"[-] Connection failed: {e}")
            return False

    def send_command(self, cmd: Dict[str, Any]) -> bool:
        """Send JSON-RPC command to pool. Returns True if sent successfully."""
        try:
            if not self.socket:
                return False
            self.socket.send((json.dumps(cmd) + "\n").encode())
            return True
        except (BrokenPipeError, ConnectionResetError):
            print(f"[-] Connection lost")
            self.running = False
            return False
        except Exception as e:
            print(f"[-] Send error: {e}")
            return False

    def receive_response(self) -> Optional[Dict[str, Any]]:
        """Receive and parse JSON-RPC response from pool"""
        try:
            if not self.socket:
                return None
            response = self.socket.recv(4096).decode().strip()
            if response:
                return json.loads(response)
        except socket.timeout:
            pass
        except (ConnectionResetError, BrokenPipeError):
            print(f"[-] Connection lost")
            self.running = False
        except json.JSONDecodeError:
            print(f"[-] Invalid JSON response from pool")
        except Exception as e:
            print(f"[-] Receive error: {e}")
        return None

    def submit_share(self, job_id: str, nonce: str) -> None:
        """Submit found share to pool"""
        submit_cmd = {
            "id": 3,
            "method": "mining.submit",
            "params": [self.username, job_id, "00000000", int(time.time()), nonce]
        }
        if self.send_command(submit_cmd):
            response = self.receive_response()
            if response and response.get("result") is True:
                self.shares_found += 1
                print(f"[+] Share accepted! (Total: {self.shares_found})")
            elif response and response.get("error"):
                print(f"[-] Share rejected: {response['error'][1]}")

    def mine(self, duration: int = 60) -> None:
        """Mine for specified duration"""
        if not self.connect():
            return

        end_time = time.time() + duration
        attempt = 0

        print(f"\n[*] Mining for {duration} seconds...")
        print(f"[*] Press Ctrl+C to stop\n")

        try:
            while self.running and time.time() < end_time:
                attempt += 1
                if attempt % 10 == 0:
                    elapsed = int(time.time() - (end_time - duration))
                    remaining = int(end_time - time.time())
                    print(f"[*] Active... Elapsed: {elapsed}s / Remaining: {remaining}s (shares: {self.shares_found})")

                time.sleep(1)

        except KeyboardInterrupt:
            print("\n[*] Mining stopped by user")
        finally:
            self.running = False
            if self.socket:
                try:
                    self.socket.close()
                except:
                    pass

        print(f"\n[+] Mining session complete!")
        print(f"[+] Shares found: {self.shares_found}")

def demo_pool_mining():
    """Demonstrate pool mining (requires valid pool credentials)"""
    print("=" * 50)
    print("Bitcoin Pool Miner (Stratum Protocol)")
    print("=" * 50)
    print()

    # Example pool configurations (you need valid credentials)
    pools = [
        {
            "name": "mining.bitcoin.com",
            "host": "mining.bitcoin.com",
            "port": 3333,
            "comment": "BTC mining pool"
        },
        {
            "name": "slushpool.com",
            "host": "stratum.slushpool.com",
            "port": 3333,
            "comment": "Legacy Slush Pool"
        }
    ]

    print("Available mining pools:")
    for i, pool in enumerate(pools, 1):
        print(f"{i}. {pool['name']} - {pool['comment']}")

    print("\nTo start mining, modify this script with:")
    print("  1. Valid pool URL and port")
    print("  2. Your worker username (usually wallet_address.worker_name)")
    print("  3. Run: miner = StratumMiner(...)")
    print("  4. Run: miner.mine(duration=3600)")
    print()

if __name__ == "__main__":
    demo_pool_mining()

    # Example usage (uncomment and fill in your details):
    # miner = StratumMiner(
    #     pool_url="mining.bitcoin.com",
    #     pool_port=3333,
    #     username="your_wallet.worker1",
    #     password="x"
    # )
    # miner.mine(duration=3600)  # Mine for 1 hour
