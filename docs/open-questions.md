# Open questions

Points that still need an answer. Remove a row once it is settled and update the pages it affects.

## Answer first

These decide what to buy or can change the wiring.

| # | Question | Why it matters | Current assumption |
| --- | --- | --- | --- |
| 1 | Which safety relay and contactors will be used? | Sets how many contacts each switch needs, and the terminals for `PEND_1_ES_CH` and `PEND_2_ES_CH` | Two-channel relay with K1 and K2 |
| 2 | Will the limit switches and e-stop buttons have 3 NC contacts? | The parts list shows fewer | 3 NC with a two-channel relay |
| 3 | Will the Z axes get brakes? | A raised plate can fall when power is cut. A brake also needs a control output, and no pin is reserved | Recommended, not in the parts list |
| 4 | Does each rivet gun have 4 or 5 solenoids? | Drawing v1.3 shows 5, with the new R_trigger. The sheet lists 4, including a "triggered solenoid". A fifth one needs 2 more Ctrl_B pins and 2 more relays | Pins kept for 4 |
| 5 | Is Y2 the same as R_L_handle, and Y3 the same as R_L_Gun? | Decides the pins for Y3: PC3 and PC8, or PC4 and PC9 | Yes to both |
| 6 | Are there 3 or 5 indicator lights, and what do IND_4 and IND_5 show? | The drawing says "PIN X5" with 3 lights and a buzzer, the parts list has 5 lights and a buzzer | 6 outputs, with IND_4 on PA8 and IND_5 on PA7 |
| 7 | Should P_X2 and P_X3 be NO? | The bed rotation motor will be added at the end. If these sensors prove that the gantry is clear of the bed, a broken wire on an NC sensor would read as "clear" | NC, as in the parts list. NO is recommended |
| 8 | What current do the water pumps draw? | They run through the FA relay terminal of the spindle VFD, which may not be rated for a pump | Powered from the VFDs, as in the parts list |

## Parts to identify

| # | Part | What is needed |
| --- | --- | --- |
| 9 | F407VET6 board | Photo or shop link, to check its onboard parts and crystal |
| 10 | Proximity sensors, including the rivet sensors | Model, and NPN or PNP. It decides how the opto-isolators are wired |
| 11 | X driver, ZDM-2HA865 | Input voltage, shortest pulse, supply range (PSU_1 is 70 V) and which ENA level releases the motor |
| 12 | Drivers for Z_A_2 and Z_B_2 (spindles) | Model, input voltage and ENA behaviour |
| 13 | Y and Z rivet drivers | Check the labels. The figures come from the base YKD2608MH manual and Leadshine's DM860 manual, and other brands also sell a DM860 |
| 14 | PSU_3 and PSU_4 for the Z motors | Model and voltage |
| 15 | Spindle VFDs | RS485 support, address, baud rate and parity |
| 16 | Rivet VFDs | Model, and whether one run/stop signal is enough |
| 17 | Relay module | Works from 3.3 V, 4 mA or less per input, high or low trigger, contact rating |
| 18 | Rivet solenoids | Voltage and current |

## Wiring details

| # | Question | Note |
| --- | --- | --- |
| 19 | Which is right for the pump neutral, T or N? | Pump A goes to T and pump B to N |
| 20 | How is the X encoder plug wired? | The destination cells in the parts list are empty |
| 21 | Keep the safety relay status input on Ctrl_B (PB12)? | Recommended. PB12 becomes free without it |
| 22 | Is the main pendant e-stop wired directly to the safety relay? | Drawing v1.2 shows both that line and an ESP32 input |
| 23 | How does an axis move off a limit switch it has hit? | The open limit keeps the power off, so the relay cannot reset until the switch closes. Decide between moving it by hand with the power locked off and a supervised override |
| 24 | Are P_ZA1, P_ZA3, P_ZB1 and P_ZB3 the upper sensors? | The parts list calls them "bottom range" sensors. These docs treat them as the sensors just below the top position |
| 29 | Where does COM of each rivet VFD go: to 0 V or to the relay contact? | The Google Sheet now says 0 V, with no wire tag. [wiring.md](wiring.md#rivet-guns) still has `VFD_RVT_A_COM` and `VFD_RVT_B_COM` going to the relay contact, from the older parts list PDF |

## Mechanics and software

| # | Question | Note |
| --- | --- | --- |
| 25 | What is the final X travel? | First given as about 2.5 m, later as a 4 m axis with a 3 m bed and 0.5 m free at each end |
| 26 | How wide are the plates, and what is the smallest allowed gap between them? | Needed for the Y_A and Y_B collision check |
| 27 | What are the serial message IDs, timeouts and retry rules, and the Ctrl_A baud rate? | The frame format in [architecture.md](architecture.md#1-connectivity-and-protocols) is a proposal |
| 28 | Is SQLite the right database? | Proposed |

## Corrections for the source files

These are small errors in the drawing. They do not affect the pages here.

- Drawing v1.2: nothing shows what the Emergency Stop relay module cuts.
