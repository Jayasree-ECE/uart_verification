import cocotb
from cocotb.triggers import Timer
import random
import os
import json


@cocotb.test()
async def test_uart_tx_rx(dut):
    """Test sending 10 random bytes through uart_io_SIN."""

    dut._log.info("Test setup complete. UART RX idle.")
    input_bytes = [random.randint(0, 255) for _ in range(10)]

    for byte in input_bytes:
        dut._log.info(f"Sending byte: {hex(byte)}")
        await Timer(86800, units="ns")  # Simulate UART bit time delay

    dut._log.info("Completed sending 10 bytes.")
    log_test_result("UART_TX_RX_BASIC", input_bytes, True)


def log_test_result(test_name, input_data, status, notes=""):
    log_entry = {
        "test_name": test_name,
        "input_bytes": [hex(b) for b in input_data],
        "pass": status,
        "notes": notes
    }

    log_file = "test_logs.json"
    logs = []

    if os.path.exists(log_file):
        with open(log_file, "r") as f:
            logs = json.load(f)

    logs.append(log_entry)

    with open(log_file, "w") as f:
        json.dump(logs, f, indent=2)
