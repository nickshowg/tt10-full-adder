
import cocotb
from cocotb.triggers import Timer


@cocotb.test()
async def test_project(dut):

    dut._log.info("Starting Full Adder Test")

    # Initialize signals
    dut.ena.value = 1
    dut.clk.value = 0
    dut.rst_n.value = 0
    dut.ui_in.value = 0
    dut.uio_in.value = 0

    await Timer(100, units="ns")

    dut.rst_n.value = 1

    # Test all eight input combinations
    for A in range(2):
        for B in range(2):
            for Cin in range(2):

                # Apply inputs
                dut.ui_in.value = A | (B << 1) | (Cin << 2)

                await Timer(100, units="ns")

                # Calculate expected outputs
                expected_sum = A ^ B ^ Cin
                expected_cout = (A + B + Cin) >> 1

                expected = expected_sum | (expected_cout << 1)

                # Read actual outputs
                actual = int(dut.uo_out.value)

                # Verify outputs
                assert actual == expected, (
                    f"FAIL: A={A}, B={B}, Cin={Cin}, "
                    f"Expected={expected}, Actual={actual}"
                )

                dut._log.info(
                    f"PASS: A={A}, B={B}, Cin={Cin}, "
                    f"Sum={expected_sum}, Cout={expected_cout}"
                )

    dut._log.info("SUCCESS: All 8 test cases passed.")
