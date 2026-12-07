
/*
 * Copyright (c) 2026 Nicholas Slater
 * SPDX-License-Identifier: Apache-2.0
 */

`default_nettype none

module tt_um_nickshowg_full_adder (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,
    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,
    input  wire       ena,
    input  wire       clk,
    input  wire       rst_n
);

    // Full Adder inputs
    wire A   = ui_in[0];
    wire B   = ui_in[1];
    wire Cin = ui_in[2];

    // Full Adder outputs
    wire Sum;
    wire Cout;

    // Combinational logic
    assign Sum = A ^ B ^ Cin;
    assign Cout = (A & B) | (A & Cin) | (B & Cin);

    // Assign output pins
    assign uo_out[0] = Sum;
    assign uo_out[1] = Cout;
    assign uo_out[7:2] = 6'b000000;

    // Unused bidirectional pins
    assign uio_out = 8'b00000000;
    assign uio_oe  = 8'b00000000;

    // Unused inputs
    wire _unused = &{ena, clk, rst_n,
                     ui_in[7:3], uio_in, 1'b0};

endmodule
