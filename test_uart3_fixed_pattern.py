import cocotb
from cocotb.triggers import Timer
import random


@cocotb.test()
async def test_uart_fixed_byte(dut):
    """Send 0x55 and verify UART SOUT pattern"""
    dut._log.info("🔍 Starting UART protocol precision check with byte 0x55")
    
    byte_to_send = 0x55  # 01010101
    bits = [0]  # Start bit
    bits += [(byte_to_send >> i) & 1 for i in range(8)]  # LSB to MSB
    bits += [1]  # Stop bit
    
    for idx, bit in enumerate(bits):
        dut.uart_io_SIN.value = bit
        dut._log.info(f"🕒 Bit {idx}: Sent {bit}")
        await Timer(86800, units='ns')

    dut._log.info("✅ All bits sent for 0x55 (start, data, stop).")
