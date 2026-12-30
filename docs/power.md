# Power and distribution board (DB)

**Status: proposal.** avi confirmed that the workshop has a three-phase supply, plans a three-phase bed rotation motor for later, and chose one 2-pole RCCB per plate and a single K1 and K2 pair. The spindle and rivet VFDs run on 220 V single-phase. Everything else here is a recommendation. Current figures are estimates, because the VFD input currents are not known yet. A qualified electrician must confirm the sizes, cables and earthing before anything is bought or wired.

> [!WARNING]
> Every 220 V load, including the spindle VFDs, connects to **one phase and neutral**. Phase to phase is about 380 to 400 V and destroys a 220 V VFD.

## Board diagram

```mermaid
flowchart TB
    IN["Three-phase supply<br/>L1, L2, L3, N, PE"] --> SW["AC_SW_MAIN<br/>main switch, 4-pole"]
    SW --> CB["CB_MAIN<br/>MCB 4-pole, 40 A"]
    CB --> SPD["SPD_MAIN<br/>surge protector, 3 phases + N"]
    CB --> EM["EM_MAIN<br/>energy meter, 3-phase 4-wire"]
    EM -->|"L3 + N, stays on"| RC["RCCB_C<br/>2-pole, 40 A, 30 mA"]
    EM -->|"L1, L2, L3"| K["K1, then K2 in series<br/>3-pole contactors, 24 V DC coils"]
    ES["Emergency stop circuit<br/>24 V DC from PSU_5"] -.->|opens| K

    K -->|"L1 + N"| RA["RCCB_A<br/>2-pole, 40 A"]
    K -->|"L2 + N"| RB["RCCB_B<br/>2-pole, 40 A"]
    K -->|"L3 + N"| RM["RCCB_M<br/>2-pole, 40 A"]
    K -.->|"L1, L2, L3 + N, later"| RBED["RCCB_BED, 4-pole<br/>+ 3-pole MCB<br/>bed rotation VFD"]

    RA --> A1["MCB 32 A, EMI filter<br/>S_VFD_A + W_Pump_A"]
    RA --> A2["MCB, size open<br/>RVT_A_VFD"]
    RB --> B1["MCB 32 A, EMI filter<br/>S_VFD_B + W_Pump_B"]
    RB --> B2["MCB, size open<br/>RVT_B_VFD"]
    RM --> M1["4 x MCB 10 A<br/>PSU_1, PSU_2, PSU_3, PSU_4"]
    RM --> M2["MCB 6 A<br/>PSU_8, punch and Z locks<br/>(proposed)"]
    RC --> C1["MCB 6 A<br/>Master_Ctrl PC, monitor"]
    RC --> C2["MCB 10 A<br/>PSU_5, PSU_6, PSU 7"]
```

K1 and K2 switch only the phases. Neutral goes from the meter to the RCCBs directly.

## Parts for the board

| Tag | Part | Poles | Starting size | Feeds |
| --- | --- | --- | --- | --- |
| AC_SW_MAIN | Main switch, lockable | 4 | 63 A | Whole machine |
| CB_MAIN | Main MCB, C-curve | 4 | 40 A | Whole machine |
| SPD_MAIN | Surge protector, type 2 | 3 + N | With the backup fuse its manual asks for | – |
| EM_MAIN | Digital energy meter, RS485 if possible | 3-phase, 4-wire | At least 40 A | – |
| K1, K2 | Contactors with auxiliary contacts, 24 V DC coils | 3 | At least 40 A | Everything the emergency stop cuts |
| RCCB_A | RCCB | 2 | 40 A, 100 or 300 mA | Plate A: spindle, pump and rivet VFD, on L1 |
| RCCB_B | RCCB | 2 | 40 A, 100 or 300 mA | Plate B: spindle, pump and rivet VFD, on L2 |
| RCCB_M | RCCB | 2 | 40 A, 100 or 300 mA | Motor supplies and solenoids, on L3 |
| RCCB_C | RCCB | 2 | 40 A, 30 mA | Controls, on L3 |
| CB_S_VFD_A, CB_S_VFD_B | MCB | 1 | 32 A | Spindle VFDs, which also power the pumps |
| CB_RVT_A, CB_RVT_B | MCB | 1 | Open, needs the input current | Rivet VFDs |
| CB_PSU_1 to CB_PSU_4 | MCB | 1 | 10 A | One motor supply each |
| CB_PSU_8 | MCB | 1 | 6 A | PSU_8, proposed 24 V supply for the punch and Z lock solenoids |
| CB_PC | MCB | 1 | 6 A | PC and monitor |
| CB_CTRL | MCB | 1 | 10 A | PSU_5, PSU_6 and PSU 7 |
| EMI_A, EMI_B | EMI filter | – | At least the MCB size | Fitted next to each spindle VFD |

- **MCBs:** C-curve. Use D-curve only if the inrush of the supplies trips them.
- **RCCB type:** VFDs can leak current that a type AC or A device does not detect correctly. Take the type (A, F or B) from the VFD manual and local rules.
- **RCCBs do not protect against overload.** That is why every load has its own MCB.
- **One RCCB per plate keeps them all 2-pole.** Grouping both spindles on one RCCB would need a 4-pole type, which costs much more.
- **RCCB ratings are at least as high as CB_MAIN.** If CB_MAIN gets bigger, so must they.
- **If one RCCB trips, the other groups keep running.** The VFDs then stop answering on RS485, but nothing reports a loss of motor power. An auxiliary contact on RCCB_M to a free Ctrl_B pin would cover that.

## Load per phase

| Phase | Loads | Estimated maximum |
| --- | --- | --- |
| L1 | S_VFD_A, W_Pump_A, RVT_A_VFD | 18 to 25 A, plus the rivet VFD |
| L2 | S_VFD_B, W_Pump_B, RVT_B_VFD | 18 to 25 A, plus the rivet VFD |
| L3 | PSU_1 to PSU_4, PSU_8, controls | 24 to 35 A, normally much less |

The spindle and rivet gun of one plate do not normally run at the same time, so they share a phase. Recalculate CB_MAIN when the VFD nameplates and the bed motor power are known.

## Box layout

A 54-module box with 3 rows of 18 holds everything, including the bed motor later, but row 3 is then full. Choose 72 modules for spare space. Module counts vary by brand.

| Row | Content | Modules |
| --- | --- | --- |
| 1 | CB_MAIN (4), SPD_MAIN (4), EM_MAIN (4 to 7) | 12 to 15 |
| 2 | RCCB_C (2), CB_PC, CB_CTRL (2), K1 and K2 (about 6), RCCB_A and RCCB_B (4) | 14 |
| 3 | RCCB_M (2), spindle and rivet MCBs (4), PSU MCBs (5), space for RCCB_BED (4) and its MCB (3) | 18 |

AC_SW_MAIN goes on the outside of the box.

## Emergency stop circuit

```mermaid
flowchart LR
    P5["PSU_5, 24 V DC<br/>stays on"] --> CH["E-stop buttons and<br/>15 limit switches, NC"]
    CH --> SR["ES_RELAY<br/>safety relay"]
    RST["Reset button"] --> FB["K1 and K2 NC auxiliary contacts"] --> SR
    SR --> K1["K1 coil"]
    SR --> K2["K2 coil"]
```

- The coils and the buttons use 24 V DC, never 220 V, because the pendants are handheld and the limit switch cables move.
- No STM32 pin or ordinary relay module drives K1 or K2.
- The auxiliary contacts stop a reset if a contactor is stuck closed.
- A two-channel relay needs two separate NC contacts per e-stop button. The ME-8111 limit switches have one, so the limit line is one channel, see [safety.md](safety.md#contacts).
- Resetting only gives power back. The machine must still home before a job.

## DC supplies

| Supply | Output | Feeds | During an emergency stop |
| --- | --- | --- | --- |
| PSU_1 | 70 V | M_Driver_X | Off |
| PSU_2 | 48 V | M_Driver_Y_A, M_Driver_Y_B | Off |
| PSU_3, PSU_4 | 70 V in the parts sheet | Z drivers | Off |
| PSU_5 | 24 V | Sensors, limit status, safety relay, secondary pendants, K1 and K2 coils | **On** |
| PSU_6 | 24 V | Lights, buzzer, main Pendent | **On** |
| PSU 7 | 12 V, converted to 5 V on the PCB | Ctrl_A, driver signal buffers, relay module coils | **On** |
| PSU_8 (proposed) | 24 V | Punch and Z lock solenoids, through the relay module contacts | Off |

PSU_5 and PSU_6 follow avi's sheet. No supply in the sheet feeds the punch and Z lock solenoids now. They need a supply that the emergency stop cuts, so they cannot share PSU_5 or PSU_6. Solenoids 1 to 3 are switched inside the rivet machine, so they should use its own supply. Check that this supply still works without the PLC.

**DC fuses, in the control box:** one 10 A slow fuse per stepper driver, rated for at least 100 V DC, and 1 to 4 A fuses for each 24 V group.

## Wiring rules

- **Give every RCCB its own neutral bar.** The neutral of a load must return through the same RCCB as its phase. Mixed neutrals make the RCCBs trip.
- Use a full-size neutral, because VFDs and power supplies load it heavily.
- Run a separate earth wire from the earth bar to each VFD, spindle body and the machine frame.
- Do not use the emergency stop as the normal way to stop, because switching VFD power often wears them out.

| Circuit | Copper cable, starting size |
| --- | --- |
| Main supply, 40 A | 10 mm² |
| Spindle VFDs, 32 A | 6 mm² |
| Motor supplies, 10 A | 2.5 mm² |
| Controls and PSU_8, 6 or 10 A | 1.5 mm² |

## Current measurement

- **Main supply:** EM_MAIN shows voltage, current and energy per phase. Connect its RS485 to the PC with its own USB adapter if it will be logged, so it does not disturb the VFD bus on Ctrl_B.
- **Spindles:** read the current from the VFDs over RS485, if the model supports it.
- Measurement is for monitoring only. The MCBs, fuses and RCCBs do the protection.

## Needed to finish the sizes

- [ ] Input current on the spindle VFD nameplate, and which terminals (R and T, or R and S) take single-phase 220 V.
- [ ] Rivet VFD model and input current.
- [ ] Bed rotation motor power and voltage.
- [ ] Rating of the workshop supply, and its earthing system.
- [ ] Current of the solenoids.
