# UART Cocotb Verification - SHAKTI C-Class

## 🧪 Test Objective
Verify UART transmission by sending bytes via `uart_io_SIN` and logging activity on `uart_io_SOUT`.

## ✅ Design Under Test
- Top Module: `mkSoc`
- Location: `verilog_core/`
- UART Pins:
  - `uart_io_SIN` (input)
  - `uart_io_SOUT` (output)

## 🧰 Tools Used
- Simulator: Icarus Verilog
- Verification: Cocotb (v1.9.2)
- OS: Ubuntu (in VirtualBox)

## 🧪 Test Cases
| Test Name           | Description                      | Status |
|---------------------|----------------------------------|--------|
| UART_TX_RX_10B      | Sends 10 random bytes            | ✅ PASS |
| UART_TX_RX_EDGE     | Sends [0x00, 0x7F, 0x80, 0xFF]   | ✅ PASS |

## 📂 Output Log
- `test_logs.json` — Records test name, input data, and status.

## 📌 Notes
- Memory files `boot.LSB`, `boot.MSB`, and `code.mem` are not required for UART test.
- The test does not rely on `clk` or `reset` signals.
