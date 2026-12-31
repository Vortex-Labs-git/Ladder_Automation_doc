# CLAUDE.md

Context for Claude Code. This repository holds design documentation only. There is no firmware or PC software in it yet.

## The machine

A gantry CNC, called "Automated Ladder Machine" on the drawing, that drills aluminium and then rivets the holes. It works at fixed, known points, not on free-form G-code paths.

- **X** moves the gantry. **Y_A** (left) and **Y_B** (right) are independent axes on that gantry, with 1 m of travel each on a 1.5 m gantry, so their zones overlap and the plates can collide.
- X has one motor, on the left side. There are two rails on the left and one on the right.
- On both plates the rivet gun is on the left and the spindle on the right.
- The rivet guns are solenoid guns. Each gun is on its Z plate, but the rivet machine stands near the controllers and sends rivets to the gun through a tube.
- Each Y axis carries a plate with two **Z** units. That makes 7 stepper motors: X, Y_A, Y_B, Z_A_1, Z_A_2, Z_B_1, Z_B_2.
- **On each Z plate, motor 1 and sensors and limits 1 and 2 are the rivet gun. Motor 2 and sensors and limits 3 and 4 are the spindle.** avi changed the sensor order. Before, 1 and 2 were on the spindle, so older notes can be wrong.
- Spindles are 2.2 kW, water cooled, each with its own VFD and pump.

## Who does what

| Board | Role | Toolchain |
| --- | --- | --- |
| Master_Ctrl (PC) | ROS 2, job sequence, UI, database. One Python script per board owns its serial port and sets up its ROS node | ROS 2, Python |
| Ctrl_A (STM32F407VET6) | 7 motors, 15 proximity sensors, 15 limit switches, 4 Z lock solenoids | STM32CubeIDE, ST-LINK |
| Ctrl_B (NUCLEO-L073RZ) | Rivet guns, spindle VFDs over RS485, lights, buzzer, 2 secondary pendants | STM32CubeIDE |
| Pendent (ESP32 WROOM) | Main hand control, USB serial to the PC | Not decided |

## Decisions by avi, the project owner

Treat these as settled. Do not reopen them unless avi asks.

| Decision | Why |
| --- | --- |
| Event-based control: the PC sends an event, the board runs it, reports back, then the PC sends the next | Drilling and riveting take variable time, so steps follow events, not a fixed timeline |
| X moves first, then Y_A and Y_B together. Z runs as separate drill and rivet events | X and Y only position the heads |
| ROS 2 runs only on the PC. The boards use plain USB serial, not micro-ROS | Keeps the firmware simple |
| STM32F407VET6 for motion | Faster, with more pins and timers than the Nucleo, and cheaper |
| Keep the Nucleo L073RZ, used as Ctrl_B | It was already bought, and its pins are enough for this job |
| **No wire between Ctrl_A and Ctrl_B** | All data goes through Master_Ctrl |
| **No safety relay status input and no hold input on Ctrl_A** | Ctrl_A has only driver, sensor and Z lock signals, plus serial and debug |
| Limit switches are end limits tied to the emergency stop. Homing and positions use the proximity sensors | A limit hit must stop the whole system |
| Limit switches also connect to Ctrl_A | The log must show which limit was hit |
| Secondary pendants, lights and buzzer are on Ctrl_B | Leaves Ctrl_A for motion |
| Emergency stop cuts power on the AC side | Shown on drawing v1.3 |
| Limit switches are ME-8111, with 4 terminals: one NO and one NC contact. Both NC wires of each switch come to the control box, where all 15 NC contacts are joined in one series line to the safety relay for K1 and K2. Each NO contact goes through an optocoupler to Ctrl_A, on = limit hit | NC cuts the power even when a wire breaks |
| All proximity and rivet sensors are NC, except P_ZA1, P_ZA3, P_ZB1 and P_ZB3 and the rivet fired sensors `Sensor_RVT_A_1` and `Sensor_RVT_B_1`, which are NO | In the latest parts list. With NO, a broken wire on an upper Z sensor reads as "plate not up" |
| The 4 Z home sensors are SN04-P (PNP NO) and the other 11 proximity sensors are SN04-P2 (PNP NC) | With PNP, a signal wire that touches the frame reads as off |
| The machine uses the workshop's three-phase supply. 220 V loads connect to one phase and neutral | A three-phase bed rotation motor will be added at the end |
| Sensor signals reach the STM32 through an optocoupler board, at 0 to 3.3 V. The sheet says so only in the Notes column, with no separate rows for the board | Keeps 24 V away from the STM32 pins |
| For now, PUL-, DIR- and ENA- of all 7 drivers go through 74ACT245 buffers with a 5 V supply. The sheet says so only in the Notes column | The driver current then flows through the buffer, not the STM32 pin |
| All four Z drivers are the same as the Y drivers, YKD2608MH-DK | 24 to 110 V DC, so 70 V from PSU_3 and PSU_4 is in range |
| Two boards. Board 1 is the power cabinet: AC parts at the top, DC supplies at the bottom, with a metal plate between them. Board 2 has the drivers and MCUs | Keeps power and control apart |
| PSU 7 gives 12 V, and the PCB converts it to 5 V | For the MCU side and the driver buffers |
| 4 solenoids lock the Z plates, `SOL_LOCK_Z_A_1`, `_A_2`, `_B_1` and `_B_2`, on Ctrl_A pins PA3, PC0, PA4 and PA5. Pin off = locked | Ctrl_A moves the Z motors, so it can lock without waiting for the PC. The solenoid type is still open |
| avi removed the PLC of the rivet machine. Ctrl_B uses the same terminals, and relay contacts close Y2 to Y5 to the machine's COM | We override the PLC signals. COM is not 0 V |
| IND_4 and IND_5 are additional lights | Not in the drawing |
| Each rivet gun has 4 solenoids, `SOL_RVT_A_1` to `_4` and `SOL_RVT_B_1` to `_4` | As in the parts sheet and drawing v1.3. Solenoid 4 is R_punch |
| The rivet VFD, solenoids 1 to 3 (Y2, Y3, Y4) and the load sensor (X2) are in the rivet machine near the controllers. The punch solenoid and the fired sensor (X0) are on the gun | Only those two need cables to the Z plate |
| The punch solenoid replaces the manual press in avi's rivet process note | For now. It may become a stepper motor later |
| Rivet VFD signals and solenoids go through a relay module. For the VFD, the relay contact only closes SIG/Y5 to COM | The VFD is part of the rivet machine, which is one unit. We only override its signal. COM goes to the relay contact, not to 0 V. The same holds for Y2, Y3 and Y4 |
| Z homing: if the upper sensor is not triggered, move up until it is. The lower sensor sets the deepest point. Both are adjustable | Puts the plate out of the critical zone before X or Y moves |
| P_ZA1, P_ZA3, P_ZB1 and P_ZB3 are the upper (home) sensors, triggered while the plate is at home. P_ZA2, P_ZA4, P_ZB2 and P_ZB4 detect the maximum travel distance set by the user | X and Y move only when every Z plate is at home |
| No separate travel limit in Z homing. If the home sensor never triggers, the top limit switch causes an emergency stop | The limit switches already cover this |

## Recommendations, not decisions

avi has not confirmed these. Keep them labelled as recommendations or proposals wherever they appear.

- A two-channel safety relay with contactors K1 and K2, instead of a plain relay module.
- Three NC contacts on every pendant e-stop: two for the relay, one for status.
- A safety relay status input on Ctrl_B, PB12. The same signal on Ctrl_A was also recommended, but avi decided against it.
- A rubber stop within the 4 mm overtravel of each limit switch, or roller lever switches on X and Y.
- The buffer start-up circuit on Ctrl_A: 10 kΩ pull-ups, and /OE held off until the firmware is ready.
- Opto-isolators for the 24 V inputs on Ctrl_B.
- ROS interface names, firmware function names, the serial frame format, the 50 ms / 200 ms heartbeat and SQLite.
- The Z sensor self-checks and the cable sizes.
- The distribution board in [docs/power.md](docs/power.md), including all breaker sizes, the cabinet sizes and the position of each part.

## Safety rules

These hold for any firmware, software or wiring work here. Details are in [docs/safety.md](docs/safety.md).

1. The emergency stop is hardwired. Never make it depend on a board, the PC, ROS or serial.
2. X and Y move only when all four Z units are at their upper sensors.
3. Stops are local: Ctrl_A stops the motor when a sensor or limit triggers, then tells the PC. It never waits for the PC.
4. Ctrl_A cannot see a power cut. After an emergency stop the PC must tell it to stop pulses and require homing. Nothing restarts by itself.
5. If serial messages stop, Ctrl_A stops its motors and Ctrl_B switches its outputs off.
6. Never release a Z driver (ENA) while its plate is raised, because the plate can fall.
7. Never connect 24 V or a coil directly to an STM32 pin, and never join the safety circuit to the STM32 circuit.
8. Never insert a microSD card in the Ctrl_A board. Its pins are used by limit switches.
9. Hold goes through the PC, so it is not a safety function.

## Where things are

| File | Content |
| --- | --- |
| [README.md](README.md) | Overview |
| [docs/architecture.md](docs/architecture.md) | System design, ROS interfaces, functions, Z homing |
| [docs/ctrl-a-pins.md](docs/ctrl-a-pins.md) | Ctrl_A pin map and CubeIDE settings |
| [docs/ctrl-b-pins.md](docs/ctrl-b-pins.md) | Ctrl_B pin map and CubeIDE settings |
| [docs/parts.md](docs/parts.md) | Readable parts list, and parts missing from the sheet |
| [docs/rivet-process.md](docs/rivet-process.md) | Rivet cycle order and timing, from avi's note |
| [docs/wiring.md](docs/wiring.md) | Wire tags, pins and pin types, by axis |
| [docs/power.md](docs/power.md) | Proposed distribution board, breakers and DC supplies |
| [docs/cabinet/](docs/power.md#cabinet-layout) | Cabinet drawings, made by `draw.py`. Part sizes are assumed |
| [docs/safety.md](docs/safety.md) | Emergency stop, limits, Z axes |
| [docs/open-questions.md](docs/open-questions.md) | Unanswered questions |
| [docs/3d/ladder_machine_3d.html](docs/3d/ladder_machine_3d.html) | 3D animation of the machine. Layout approved by avi; part shapes and sizes are assumptions |
| [docs/sheets/](docs/sheets/README.md) | CSV copies of avi's Google Sheet, and how to sync them |
| [CNC_High_level_design.v1.3.png](CNC_High_level_design.v1.3.png) | avi's latest drawing |

## Working on these docs

- Check [docs/open-questions.md](docs/open-questions.md) before relying on a detail. If the answer is not there, ask avi. Do not guess part models, pins or contact types.
- When a question is answered, update every page it affects, remove it from the open questions, and add it to the decisions above if it is one.
- A pin change touches the pin map, `docs/wiring.md`, the sheet and its CSV. Keep all four the same.
- A part change touches the sheet, its CSV and `docs/parts.md`.
- `docs/sheets/` mirrors avi's Google Sheet. When a value in it changes, change the same cells in the real sheet too, following [docs/sheets/README.md](docs/sheets/README.md). Compare with the live sheet first and never overwrite avi's edits.
- This repository is public. Never commit the Google Sheet link.
- Use the names from the drawing and parts list exactly, such as `L_ZA1`, `Sensor_L_ZA1`, `LS_ZA1_OUT` and "Pendent".
- Draw diagrams in Mermaid, so GitHub shows them.
- The pins were checked against ST's pin data, not yet in a CubeIDE project.
