
## How it works

The 1-bit full adder is a combinational logic circuit that
adds three binary inputs: A, B, and Carry-in (Cin).

The circuit produces two outputs: Sum and Carry-out (Cout).

The Boolean equations for the full adder are:

- Sum = A XOR B XOR Cin
- Cout = AB + A(Cin) + B(Cin)

The circuit does not require a clock because the outputs
depend only on the current input values.

Full adders are commonly used in arithmetic logic units
(ALUs), processors, and multi-bit binary adders.

## How to test

Apply all eight possible input combinations and verify
that the outputs match the following truth table.

| A | B | Cin | Sum | Cout |
|---|---|-----|-----|------|
| 0 | 0 |  0  |  0  |  0   |
| 0 | 0 |  1  |  1  |  0   |
| 0 | 1 |  0  |  1  |  0   |
| 0 | 1 |  1  |  0  |  1   |
| 1 | 0 |  0  |  1  |  0   |
| 1 | 0 |  1  |  0  |  1   |
| 1 | 1 |  0  |  0  |  1   |
| 1 | 1 |  1  |  1  |  1   |

## Pinout

### Inputs

- ui_in[0]: A
- ui_in[1]: B
- ui_in[2]: Cin

### Outputs

- uo_out[0]: Sum
- uo_out[1]: Cout

All unused output pins are assigned to logic zero.

## External hardware

None.
