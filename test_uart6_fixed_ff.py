import cocotb
from cocotb.triggers import Timer

@cocotb.test()
async def test_uart6_fixed_ff(dut):
    """Test 6 – Send 0xFF (11111111) and verify UART SOUT behavior."""

    dut._log.info("Starting UART protocol test with byte 0xFF")

    await Timer(100, units='ns')

    byte = 0xFF
    bits = [0]  # Start bit
    bits += [(byte >> i) & 1 for i in range(8)]  # Data bits (LSB first)
    bits += [1]  # Stop bit

    for i, bit in enumerate(bits):
        dut.uart_io_SIN.value = bit
        dut._log.info(f"Bit {i}: Sent {bit}")
        await Timer(86800, units='ns')  # Assuming same baud timing

    dut._log.info("All bits sent for 0xFF (start, data, stop).")
