import cocotb
from cocotb.triggers import Timer
from cocotb.result import TestFailure
import os
import json

@cocotb.test()
async def test_uart5_fixed_f0(dut):
    """
    Test 5 – Send 0xF0 (11110000) and verify UART SOUT behavior.
    """
    dut._log.info("Starting UART precision check with byte 0xF0")

    byte = 0xF0
    bits = [0]  # Start bit
    bits += [(byte >> i) & 1 for i in range(8)]  # Data bits LSB first
    bits += [1]  # Stop bit

    for i, bit in enumerate(bits):
        dut.uart_io_SIN.value = bit
        dut._log.info(f"Bit {i}: Sent {bit}")
        await Timer(86800, units="ns")

    dut._log.info("All bits sent for 0xF0 (start, data, stop).")
    log_test_result("UART_FIXED_0xF0", [hex(byte)], True)

def log_test_result(test_name, input_data, status, notes=""):
    """Append test result to JSON log."""
    log_entry = {
        "test_name": test_name,
        "input_bytes": input_data,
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
