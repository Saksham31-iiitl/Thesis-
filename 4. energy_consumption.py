#!/usr/bin/env python3
import numpy as np

def main():
    # 1. Load the actual mismatch rate
    try:
        with open('p_mis.txt') as f:
            p_mis = float(f.read().strip())
    except FileNotFoundError:
        print("Error: 'p_mis.txt' not found. Please ensure it exists in this directory.")
        return
    print(f"Using measured p_mis = {p_mis:.4f}")
    

    # 2. Hardware and timing parameters (replace with your actual values if needed)
    V = 3.0                         # Supply voltage (V)
    I_sense = 0.55e-3               # Sensor current (A)
    I_proc = 9.5e-3                 # MCU active current (A)
    I_tx = 17.4e-3                  # Radio TX current (A)
    I_rx = 18.8e-3                  # Radio RX current (A)

    t_sense = 0.010                 # Sensor sampling time (s)
    t_proc = 0.005                  # Processing time (s)
    t_infer = 0.061                 # Inference time (s) - adjust if needed

    # Packet settings
    L_bytes = 200                   # Payload size (bytes) for mismatch alert
    L_bits = L_bytes * 8            # Convert to bits
    R = 250e3                       # Radio bit-rate (bps)

    # 3. Per-epoch energy calculations
    E_sense = I_sense * V * t_sense
    E_proc = I_proc * V * (t_proc + t_infer)
    T_pkt = L_bits / R
    E_tx = I_tx * V * T_pkt
    E_rx = I_rx * V * T_pkt

    # Total energy per sensing/prediction epoch
    E_epoch = E_sense + E_proc + p_mis * (E_tx + E_rx)

    print(f"Energy per epoch: {E_epoch*1e3:.3f} mJ")

    # 4. Optional parameter sweep for different p_mis values
    print("\nParameter sweep:")
    for pm in [0.1, 0.2, p_mis, 0.5]:
        E = E_sense + E_proc + pm * (E_tx + E_rx)
        print(f" p_mis={pm:.2f} -> E_epoch={E*1e3:.3f} mJ")

if __name__ == '__main__':
    main()
