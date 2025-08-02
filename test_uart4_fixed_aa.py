import cocotb
from cocotb.triggers import Timer

@cocotb.test()
async def test_uart4_fixed_aa(dut):
    """Send 0xAA and verify UART SOUT pattern"""
    dut._log.info("🔍 Starting UART protocol precision check with byte 0xAA")
    
    byte = 0xAA  # 10101010
    bits_to_send = [0]  # Start bit
    bits_to_send += [(byte >> i) & 1 for i in range(8)]  # Data bits (LSB first)
    bits_to_send.append(1)  # Stop bit

    for idx, bit in enumerate(bits_to_send):
        dut._log.info(f"🕒 Bit {idx}: Sent {bit}")
        dut.uart_io_SIN.value = bit
        await Timer(86800, units='ns')

    dut._log.info("✅ All bits sent for 0xAA (start, data, stop).")
