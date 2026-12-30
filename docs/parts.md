# Parts list

A readable version of the "Parts & Specs" tab in avi's Google Sheet, with spelling tidied. The exact copy is [parts-and-specs.csv](sheets/parts-and-specs.csv), and the sheet is the source. "Not chosen" means the product cell in the sheet is empty. Pins and wire tags are in [wiring.md](wiring.md).

| Group | Rows |
| --- | --- |
| [Computer and control boards](#computer-and-control-boards) | 6 |
| [Stepper motors](#stepper-motors) | 7 |
| [Stepper drivers](#stepper-drivers) | 7 |
| [DC power supplies](#dc-power-supplies) | 7 |
| [Limit switches](#limit-switches) | 15 |
| [Proximity sensors](#proximity-sensors) | 15 |
| [Spindles, VFDs and pumps](#spindles-vfds-and-pumps) | 6 |
| [Rivet guns](#rivet-guns) | 16 |
| [Main Pendent](#main-pendent) | 8 |
| [Secondary pendents](#secondary-pendents) | 6 |
| [Lights and buzzer](#lights-and-buzzer) | 6 |
| [Emergency stop](#emergency-stop) | 3 |
| [AC distribution board](#ac-distribution-board) | 21 |

## Computer and control boards

| Tag | Part | Product name | Connects to |
| --- | --- | --- | --- |
| Master_Ctrl | Master controller PC | Not chosen | – |
| Ctrl_A | Axis control MCU | STM32F407VET6 STM32 ARM Cortex-M4 Development Board | Master_Ctrl |
| Ctrl_B | Spindle, rivet control MCU | STM32 nucleo-64 L073RZ | Master_Ctrl |
| monitor | 22 inch HDMI monitor | Not chosen | Master_Ctrl |
| M_Ctrl_keyboard | PC Keyboard | Not chosen | Master_Ctrl |
| M_Ctrl_mouse | PC Mouse | Not chosen | Master_Ctrl |

## Stepper motors

On each plate, motor 1 moves the rivet gun and motor 2 moves the spindle.

| Tag | Part | Product name | Connects to | Specs |
| --- | --- | --- | --- | --- |
| Motor_X | X-axis Stepper Motor | NEMA 34 12.5Nm 6A 86EBP181ALC-TK0 (Shaft 14mm Key) Closed Loop | M_Driver_X | 48V DC / 6.0A |
| Motor_Y_A | Y_A plate Stepper Motor | 23HS10028-8.0 NEMA 23 Stepper with wire 2.6-3Nm (D Shaft 8x22mm) | M_Driver_Y_A | Not set |
| Motor_Y_B | Y_B plate Stepper Motor | 23HS10028-8.0 NEMA 23 Stepper with wire 2.6-3Nm (D Shaft 8x22mm) | M_Driver_Y_B | Not set |
| Motor_Z_A_1 | Z_A Rivet Gun plate stepper Motor | CW ChuangWei NEMA 34 3Nm (Shaft 14mm Key) 86BHH76-400B-35J 450A Stepper Motor | M_Driver_Z_A_1 | Not set |
| Motor_Z_A_2 | Z_A spindle plate stepper Motor | CW ChuangWei NEMA 34 3Nm (Shaft 14mm Key) 86BHH76-400B-35J 450A Stepper Motor | M_Driver_Z_A_2 | Not set |
| Motor_Z_B_1 | Z_B Rivet Gun plate stepper Motor | Not chosen | M_Driver_Z_B_1 | Not set |
| Motor_Z_B_2 | Z_B spindle plate stepper Motor | Not chosen | M_Driver_Z_B_2 | Not set |

## Stepper drivers

PUL-, DIR- and ENA- of every driver connect to Ctrl_A through a 74ACT245 buffer, see [wiring.md](wiring.md).

| Tag | Part | Product name | Connects to |
| --- | --- | --- | --- |
| M_Driver_X | X axis motor driver | ZDM-2HA865, 18-80VAC or 48-110VDC | Ctrl_A |
| M_Driver_Y_A | Y_A plate motor driver | YAKO YKD2608MH-DK Stepper Motor Driver 18-80VAC 24-110VDC 7.2A | Ctrl_A |
| M_Driver_Y_B | Y_B plate motor driver | YAKO YKD2608MH-DK Stepper Motor Driver 18-80VAC 24-110VDC 7.2A | Ctrl_A |
| M_Driver_Z_A_1 | Z_A Rivet Gun plate motor driver | YAKO YKD2608MH-DK Stepper Motor Driver 18-80VAC 24-110VDC 7.2A | Ctrl_A |
| M_Driver_Z_A_2 | Z_A Spindle plate motor driver | YAKO YKD2608MH-DK Stepper Motor Driver 18-80VAC 24-110VDC 7.2A | Ctrl_A |
| M_Driver_Z_B_1 | Z_B Rivet Gun plate motor driver | YAKO YKD2608MH-DK Stepper Motor Driver 18-80VAC 24-110VDC 7.2A | Ctrl_A |
| M_Driver_Z_B_2 | Z_B Spindle plate motor driver | YAKO YKD2608MH-DK Stepper Motor Driver 18-80VAC 24-110VDC 7.2A | Ctrl_A |

## DC power supplies

PSU 7 gives 12 V. The PCB converts it to **5 V** for the driver buffers and the + side of the driver inputs.

| Tag | Part | Product name | Connects to | Specs |
| --- | --- | --- | --- | --- |
| PSU_1 | X motor power unit | GUAN YANG GY 70V 12A GY800W Power Supply for CNC | M_Driver_X | 70V 12A |
| PSU_2 | Y motor power unit | GUAN YANG GY 48V 16A GY800W Power Supply for CNC | M_Driver_Y | 48V 16A |
| PSU_3 | Z_A motors power unit | Not chosen | M_Driver_Z_A | 70V 12A |
| PSU_4 | Z_B motors power unit | Not chosen | M_Driver_Z_B | 70V 12A |
| PSU_5 | Sensors, limit status contacts, safety relay. 2nd pendent | Not chosen | – | 24V 10A |
| PSU_6 | Indicators, buzzer, main pendent | Not chosen | – | 24V 10A |
| PSU 7 | MCU side 5v operations | Not chosen | – | 12V 10 A |

## Limit switches

All 15 are **ME-8111** plunger switches with NO and NC contacts. NC goes to the safety line, NO to Ctrl_A. avi says the switch is 2 NO + 2 NC. The number of screw terminals is still to be confirmed.

| Tag | Part | Type | Notes |
| --- | --- | --- | --- |
| Sensor_L_X1 | X axis start limit switch | Limit Switch (NO + NC) | X axis min limit |
| Sensor_L_X2 | X axis end limit switch | Limit Switch (NO + NC) | X axis max limit |
| Sensor_L_Y1 | Y axis impact limit switch | Limit Switch (NO + NC) | Y axis 2 plate impact trigger limit switch |
| Sensor_L_YA1 | Y_A axis start limit switch | Limit Switch (NO + NC) | Y_A axis min limit |
| Sensor_L_YA2 | Y_A axis end limit switch | Limit Switch (NO + NC) | Y_A axis max limit |
| Sensor_L_YB1 | Y_B axis start limit switch | Limit Switch (NO + NC) | Y_B axis min limit |
| Sensor_L_YB2 | Y_B axis end limit switch | Limit Switch (NO + NC) | Y_B axis max limit |
| Sensor_L_ZA1 | Z_A plate rivet top end limit switch | Limit Switch (NO + NC) | Z_A rivet plate min limit |
| Sensor_L_ZA2 | Z_A plate rivet bottom end limit switch | Limit Switch (NO + NC) | Z_A rivet plate max limit |
| Sensor_L_ZA3 | Z_A plate spindle top end limit switch | Limit Switch (NO + NC) | Z_A spindle plate min limit |
| Sensor_L_ZA4 | Z_A plate spindle bottom end limit switch | Limit Switch (NO + NC) | Z_A spindle plate max limit |
| Sensor_L_ZB1 | Z_B plate rivet top end limit switch | Limit Switch (NO + NC) | Z_B rivet plate min limit |
| Sensor_L_ZB2 | Z_B plate rivet bottom end limit switch | Limit Switch (NO + NC) | Z_B rivet plate max limit |
| Sensor_L_ZB3 | Z_B plate spindle top end limit switch | Limit Switch (NO + NC) | Z_B spindle plate min limit |
| Sensor_L_ZB4 | Z_B plate spindle bottom end limit switch | Limit Switch (NO + NC) | Z_B spindle plate max limit |

## Proximity sensors

Used for homing and positions. Sensors 1 and 2 on each Z plate are on the **rivet gun**, 3 and 4 on the **spindle**. The four Z home sensors are NO, model **SN04-P**. The other 11 are NC, model **SN04-P2**. Both are PNP, 10 to 30 V DC, 4 mm range.

| Tag | Part | Type | Notes |
| --- | --- | --- | --- |
| Sensor_P_X1 | X axis home proximity sensor | Proximity Sensor (NC) | X axis gantry at bed start position |
| Sensor_P_X2 | X axis start proximity sensor | Proximity Sensor (NC) | X axis gantry at end of bed from start dir |
| Sensor_P_X3 | X axis end proximity sensor | Proximity Sensor (NC) | X axis gantry at end of bed from end dir |
| Sensor_P_YA1 | Y_A axis home proximity sensor | Proximity Sensor (NC) | Y axis left screw travel start position |
| Sensor_P_YA2 | Y_A axis end proximity sensor | Proximity Sensor (NC) | Y axis left screw travel end position |
| Sensor_P_YB1 | Y_B axis home proximity sensor | Proximity Sensor (NC) | Y axis right screw travel start position |
| Sensor_P_YB2 | Y_B axis end proximity sensor | Proximity Sensor (NC) | Y axis right screw travel end position |
| Sensor_P_ZA1 | Z_A rivet plate home position sensor | Proximity Sensor (NO) | Triggered = Z_A rivet plate is at home (top). Not triggered = plate is down, X and Y must not move |
| Sensor_P_ZA2 | Z_A rivet plate max travel sensor | Proximity Sensor (NC) | Triggered = Z_A rivet plate reached the max distance set by the user. Stop moving down |
| Sensor_P_ZA3 | Z_A spindle plate home position sensor | Proximity Sensor (NO) | Triggered = Z_A spindle plate is at home (top). Not triggered = plate is down, X and Y must not move |
| Sensor_P_ZA4 | Z_A spindle plate max travel sensor | Proximity Sensor (NC) | Triggered = Z_A spindle plate reached the max distance set by the user. Stop moving down |
| Sensor_P_ZB1 | Z_B rivet plate home position sensor | Proximity Sensor (NO) | Triggered = Z_B rivet plate is at home (top). Not triggered = plate is down, X and Y must not move |
| Sensor_P_ZB2 | Z_B rivet plate max travel sensor | Proximity Sensor (NC) | Triggered = Z_B rivet plate reached the max distance set by the user. Stop moving down |
| Sensor_P_ZB3 | Z_B spindle plate home position sensor | Proximity Sensor (NO) | Triggered = Z_B spindle plate is at home (top). Not triggered = plate is down, X and Y must not move |
| Sensor_P_ZB4 | Z_B spindle plate max travel sensor | Proximity Sensor (NC) | Triggered = Z_B spindle plate reached the max distance set by the user. Stop moving down |

## Spindles, VFDs and pumps

| Tag | Part | Product name | Connects to |
| --- | --- | --- | --- |
| Spindle_A | Z_A plate Spindle | 2.2kW ER20 water cooled 4 bearing spindle | S_VFD_A |
| Spindle_B | Z_B plate spindle | 2.2kW ER20 water cooled 4 bearing spindle | S_VFD_B |
| S_VFD_A | Spindle A VFD | 2.2 KW 220v HS320 | Ctrl_B |
| W_Pump_A | Spindle A Water pump | 220V 80W | S_VFD_A |
| S_VFD_B | Spindle B VFD | 2.2 KW 220v HS320 | Ctrl_B |
| W_Pump_B | Spindle B Water pump | 220V 80W | S_VFD_B |

## Rivet guns

Each gun has 4 solenoids, and solenoid 4 is `R_punch` in the drawing. Solenoids 1 to 3, the load sensor and the rivet VFD are in the rivet machine near the controllers. It is one unit. The punch solenoid and the click sensor are on the gun.

| Tag | Part | Type | Connects to | Notes |
| --- | --- | --- | --- | --- |
| RVT_A | Z_A plate Rivet Gun | Rivet Gun | RVT_A_VFD | – |
| RVT_B | Z_B plate Rivet Gun | Rivet Gun | RVT_B_VFD | – |
| RVT_A_VFD | Rivet Gun A VFD | VFD | Ctrl_B | Inside the rivet machine. We only override its signal (SIG/Y5 to COM) |
| SOL_RVT_A_1 | Rivet Gun A solenoid 1 | Solenoid | Ctrl_B | Rivet holder move forward and grabs rivet |
| SOL_RVT_A_2 | Rivet Gun A solenoid 2 | Solenoid | Ctrl_B | Get rivet from chamber |
| SOL_RVT_A_3 | Rivet Gun A solenoid 3 | Solenoid | Ctrl_B | Open chamber |
| Sensor_RVT_A_1 | Rivet Gun A click sensor | Rivet Sensor (NO) | Ctrl_B | Rivet gun click detection sensor |
| Sensor_RVT_A_2 | Rivet Gun A load sensor | Rivet Sensor (NC) | Ctrl_B | Rivet load full detection sensor |
| SOL_RVT_A_4 | Rivet Gun A punch solenoid | Solenoid | Ctrl_B | – |
| RVT_B_VFD | Rivet Gun B VFD | VFD | Ctrl_B | Inside the rivet machine. We only override its signal (SIG/Y5 to COM) |
| SOL_RVT_B_1 | Rivet Gun B solenoid 1 | Solenoid | Ctrl_B | Rivet holder move forward and grabs rivet |
| SOL_RVT_B_2 | Rivet Gun B solenoid 2 | Solenoid | Ctrl_B | Get rivet from chamber |
| SOL_RVT_B_3 | Rivet Gun B solenoid 3 | Solenoid | Ctrl_B | Open chamber |
| Sensor_RVT_B_1 | Rivet Gun B click sensor | Rivet Sensor (NO) | Ctrl_B | Rivet gun click detection sensor |
| Sensor_RVT_B_2 | Rivet Gun B load sensor | Rivet Sensor (NC) | Ctrl_B | Rivet load full detection sensor |
| SOL_RVT_B_4 | Rivet Gun B punch solenoid | Solenoid | Ctrl_B | – |

## Z lock solenoids

Power on = unlocked, power off = locked.

| Tag | Part | Type | Connects to | Zone |
| --- | --- | --- | --- | --- |
| SOL_LOCK_Z_A_1 | Z_A rivet gun plate lock solenoid | Solenoid | Ctrl_A | Z_A-Axis |
| SOL_LOCK_Z_A_2 | Z_A spindle plate lock solenoid | Solenoid | Ctrl_A | Z_A-Axis |
| SOL_LOCK_Z_B_1 | Z_B rivet gun plate lock solenoid | Solenoid | Ctrl_A | Z_B-Axis |
| SOL_LOCK_Z_B_2 | Z_B spindle plate lock solenoid | Solenoid | Ctrl_A | Z_B-Axis |

## Main Pendent

| Tag | Part | Type | Product name | Notes |
| --- | --- | --- | --- | --- |
| Pendent | Main Pendent controller | MCU | ESP32 WROOM | USB serial to the PC |
| PEND_M_TFT | Main Pendent display | Display | 3.5 inch TFT | – |
| PEND_M_MENU | Main Pendent menu selection | Push Button | – | – |
| PEND_M_ARROW | Main Pendent arrow keys | Push Button | – | – |
| PEND_M_AXIS | Main Pendent axis selector | Selector Switch | – | X, Y_A, Y_B, Z_A_1, Z_A_2, Z_B_1, Z_B_2 |
| PEND_M_SPEED | Main Pendent speed selector | Selector Switch | – | – |
| PEND_M_WHEEL | Main Pendent hand wheel | Hand Wheel | – | – |
| PEND_M_ESTOP | Main Pendent emergency stop | Emergency Stop Button (NC) | – | Wired directly to the Emergency Stop relay |

## Secondary pendents

| Tag | Part | Type | Connects to | Notes |
| --- | --- | --- | --- | --- |
| PEND_1_START | Secondary Pendent 1 start button | Push Button (NO) | Ctrl_B | – |
| PEND_1_HOLD | Secondary Pendent 1 hold button | Push Button (NC) | Ctrl_B | – |
| PEND_1_ESTOP | Secondary Pendent 1 emergency stop | Emergency Stop Button (NC) | Ctrl_B, ES_RELAY | Separate contacts for Ctrl_B and the Emergency Stop relay |
| PEND_2_START | Secondary Pendent 2 start button | Push Button (NO) | Ctrl_B | – |
| PEND_2_HOLD | Secondary Pendent 2 hold button | Push Button (NC) | Ctrl_B | – |
| PEND_2_ESTOP | Secondary Pendent 2 emergency stop | Emergency Stop Button (NC) | Ctrl_B, ES_RELAY | Separate contacts for Ctrl_B and the Emergency Stop relay |

## Lights and buzzer

| Tag | Part | Specs | Notes |
| --- | --- | --- | --- |
| IND_RED | Red light | 24V | – |
| IND_YELLOW | Yellow light | 24V | – |
| IND_GREEN | Green light | 24V | – |
| IND_4 | Indicator light 4 | 24V | Additional light, not in the drawing |
| IND_5 | Indicator light 5 | 24V | Additional light, not in the drawing |
| Buzzer 1 | Buzzer | 24V | – |

## Emergency stop

| Tag | Part | Connects to | Notes |
| --- | --- | --- | --- |
| ES_RELAY | Emergency Stop relay | – | Cuts the AC side. Proposed: two-channel safety relay |
| K1 | Safety contactor 1 | ES_RELAY | – |
| K2 | Safety contactor 2 | ES_RELAY | – |

## AC distribution board

The design and the reasons are in [power.md](power.md). It is a proposal, and all sizes still need confirming.

| Tag | Part | Type | Specs | Connects to | Notes |
| --- | --- | --- | --- | --- | --- |
| AC_SW_MAIN | 4 pole lockable Main switch | Main Switch | 63A | CB_MAIN | Three-phase supply input: L1, L2, L3, N |
| CB_MAIN | 4 pole, C-curve Main MCB | MCB | 40A | EM_MAIN | Size to confirm |
| SPD_MAIN | 3 phase + N type 2 surge protector | SPD | Not set | CB_MAIN | Backup fuse as its manual asks |
| EM_MAIN | 3 phase 4 wire Energy Meter with RS485 | Energy meter | At least 40A | CB_MAIN | – |
| K1, K2 | K1 and K2, 3 pole with 24V DC coil | Contactor | 40A | ES_RELAY | Same 2 contactors as in the safety section. With auxiliary contacts |
| RCCB_A | 2 pole RCCB for plate A | RCCB | 40A, 100 or 300mA | CB_S_VFD_A, CB_RVT_A | Phase L1, after K1 and K2. Type (A, F or B) from the VFD manual |
| RCCB_B | 2 pole RCCB for plate B | RCCB | 40A, 100 or 300mA | CB_S_VFD_B, CB_RVT_B | Phase L2, after K1 and K2. Type (A, F or B) from the VFD manual |
| RCCB_M | 2 pole RCCB for motor supplies | RCCB | 40A, 100 or 300mA | CB_PSU_1, CB_PSU_2, CB_PSU_3, CB_PSU_4 | Phase L3, after K1 and K2. Type to confirm |
| RCCB_C | 2 pole RCCB for controls | RCCB | 40A, 30mA | CB_PC, CB_CTRL | Phase L3, before K1 and K2. Stays on in an emergency stop |
| CB_S_VFD_A | 1 pole MCB for spindle A VFD | MCB | 32A | S_VFD_A | Phase L1. Confirm with the VFD input current |
| CB_RVT_A | 1 pole MCB for rivet gun A VFD | MCB | Not set | RVT_A_VFD | Phase L1. Size needs the VFD input current |
| CB_S_VFD_B | 1 pole MCB for spindle B VFD | MCB | 32A | S_VFD_B | Phase L2. Confirm with the VFD input current |
| CB_RVT_B | 1 pole MCB for rivet gun B VFD | MCB | Not set | RVT_B_VFD | Phase L2. Size needs the VFD input current |
| CB_PSU_1 | 1 pole MCB for X motor supply | MCB | 10A | PSU_1 | Phase L3. Size to confirm |
| CB_PSU_2 | 1 pole MCB for Y motor supply | MCB | 10A | PSU_2 | Phase L3. Size to confirm |
| CB_PSU_3 | 1 pole MCB for Z_A motor supply | MCB | 10A | PSU_3 | Phase L3. Size to confirm |
| CB_PSU_4 | 1 pole MCB for Z_B motor supply | MCB | 10A | PSU_4 | Phase L3. Size to confirm |
| CB_PC | 1 pole MCB for PC and monitor | MCB | 6A | Master_Ctrl, monitor | Phase L3. Size to confirm |
| CB_CTRL | 1 pole MCB for control supplies | MCB | 10A | PSU_5, PSU_6, PSU 7 | Phase L3. Size to confirm |
| EMI_A | EMI filter for spindle A VFD | EMI Filter | 32A | S_VFD_A | Between CB_S_VFD_A and the VFD. Size to confirm |
| EMI_B | EMI filter for spindle B VFD | EMI Filter | 32A | S_VFD_B | Between CB_S_VFD_B and the VFD. Size to confirm |

## Needed, but not in the sheet

The docs use these parts, but the sheet has no row for them.

| Part | Quantity | Used for | Status |
| --- | --- | --- | --- |
| 74ACT245 buffer, 5 V supply | 3 | PUL-, DIR- and ENA- of the 7 drivers, 21 signals | Decided for now |
| 10 kΩ pull-up resistors for the buffers | 22 | One per signal to 3.3 V, one for /OE to 5 V | Recommended |
| Optocoupler board, 24 V in and 3.3 V out | 30 channels | 15 proximity sensors and 15 limit switches on Ctrl_A | Decided, model not chosen |
| Opto-isolator channels for Ctrl_B | 10 | 4 rivet sensors and 6 pendant contacts | Recommended |
| Relay module, 3.3 V input | 16 channels | Rivet VFD run, solenoids, lights and buzzer | Decided, model not chosen |
| Relay module, 3.3 V input | 4 channels | Z lock solenoids on Ctrl_A | Decided, model not chosen |
| RS485 module, 3.3 V | 1 | Spindle VFDs | Model not chosen |
| USB-serial adapter | 1 | Ctrl_A to the PC | Model not chosen |
| Reset button | 1 | Emergency Stop relay | Recommended |
| PSU_8, 24 V, with its MCB | 1 | Punch and Z lock solenoids, cut by the emergency stop | Proposed |
