# UART Protocol Bug Verification

## Objective

To identify and analyze a UART protocol-level bug in the `mkSoc` module of the SHAKTI C-Class SoC using Cocotb-based testbenches.

---

## Summary of Observations

| Test No. | Input Type         | Input Bytes     | Stop Bit Error Observed | Remarks                                           |
|----------|--------------------|------------------|--------------------------|---------------------------------------------------|
| 1        | Random Data        | 10 random bytes  | Not Checked              | Sanity test to confirm the input stimulus path.   |
| 2        | Random Data        | 10 random bytes  | Yes                      | Stop bit incorrectly low (logic 0) on all bytes.  |
| 3        | Fixed Pattern      | 0x55             | Yes                      | Stop bit failure reproduced with known pattern.   |
| 4        | Fixed Pattern      | 0xAA             | No                       | Stop bit correct; suggests pattern-specific bug.  |
| 5        | Fixed Pattern      | 0xF0             | No                       | Valid stop bit; bug not triggered.                |
| 6        | Fixed Pattern      | 0xFF             | No                       | Valid stop bit; bug not triggered.                |

---

## Test Descriptions

### Test 1: Random Byte Transmission (Input Path Sanity)

- Description: Sent 10 random bytes via `uart_io_SIN`.
- Purpose: Validate that input mechanism works and data is driven on the input line.
- Observation: Transmission successful. No output (`SOUT`) verification performed.
- Result: Pass

---

### Test 2: Random Byte Transmission with Stop Bit Monitoring

- Description: Sent 10 random bytes.
- Purpose: Check if the UART protocol maintains correct stop bit (should be logic high).
- Observation: All received stop bits were logic 0 — a protocol violation.
- Result: Fail

---

### Test 3: Fixed Byte Transmission with 0x55 (Pattern 01010101)

- Description: Sent a single byte with alternating bits.
- Purpose: Observe if the stop bit failure is reproducible with known toggling pattern.
- Observation: Stop bit was logic 0 after transmission — same as with random data.
- Result: Fail

---

### Test 4: Fixed Byte Transmission with 0xAA (Pattern 10101010)

- Description: Sent a single byte with alternating bits.
- Purpose: Compare behavior with complementary pattern to 0x55.
- Observation: Stop bit was correct (logic high); UART frame was valid.
- Result: Pass

---

### Test 5: Fixed Byte Transmission with 0xF0 (Pattern 11110000)

- Description: Sent a single byte with grouped high and low bits.
- Purpose: Test a different bit pattern.
- Observation: Stop bit was correctly transmitted.
- Result: Pass

---

### Test 6: Fixed Byte Transmission with 0xFF (Pattern 11111111)

- Description: Sent a byte with all high bits.
- Purpose: Observe stop bit behavior after continuous high bits.
- Observation: Stop bit was correctly transmitted.
- Result: Pass

---

## Conclusion

- The UART transmitter violates the protocol by incorrectly sending a low stop bit (logic 0) under specific input patterns.
- The issue is input-pattern dependent:
  - Triggered with 0x55.
  - Not triggered with 0xAA, 0xF0, or 0xFF.
- Likely bug is in the UART TX logic — possibly stop bit generation or FSM transition.

---

## Recommendations

- Investigate the UART transmitter RTL logic, especially the stop bit generation logic and FSM transitions.
- Add assertions in RTL to check for `stop_bit == 1` during stop bit phase.
- Perform waveform-level debug using GTKWave or similar.
- Extend testing with additional patterns like 0x0F, 0x00, 0x33 to find more triggering combinations.
