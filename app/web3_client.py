import os
from dotenv import load_dotenv
from web3 import Web3

load_dotenv()


def get_web3() -> Web3:
    rpc_url = os.getenv("BESU_RPC_URL", "http://127.0.0.1:8545")
    return Web3(Web3.HTTPProvider(rpc_url, request_kwargs={"timeout": 5}))


def get_blockchain_status() -> dict:
    web3 = get_web3()
    connected = web3.is_connected()
    result = {"connected": connected, "rpc_url": os.getenv("BESU_RPC_URL", "http://127.0.0.1:8545")}
    if connected:
        result.update({
            "chain_id": web3.eth.chain_id,
            "latest_block": web3.eth.block_number,
            "client_version": web3.client_version,
        })
    return result
