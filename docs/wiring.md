# Wiring

These tables come from the [wiring workbook](files/CNC_wiring_list_with_pins.xlsx), which follows the [parts list](files/CNC_Machine_Parts.pdf). The tags are the wire labels. Pin choices are explained in the [Ctrl_A](ctrl-a-pins.md) and [Ctrl_B](ctrl-b-pins.md) pin maps.

> [!WARNING]
> Never connect 24 V, a solenoid or a relay coil directly to an STM32 pin. Read [safety.md](safety.md) before wiring, and check [open-questions.md](open-questions.md), because some wiring depends on parts that are not chosen yet.

## How each signal connects

| Signal | Path |
| --- | --- |
| Driver PUL-, DIR-, ENA- | STM32 pin → 74ACT245 buffer with 5 V supply → driver. PUL+, DIR+ and ENA+ go to 5 V |
| 24 V sensors, limit status contacts, pendant buttons | 24 V side of an opto-isolator → 3.3 V output side → STM32 pin |
| Solenoids, rivet VFD run, lights, buzzer | STM32 pin → relay module → load |
| Spindle VFDs | STM32 USART → 3.3 V RS485 module → both VFDs on one cable |
| E-stop and limit safety contacts | Own wires to the safety relay, never joined to the STM32 circuit |

Every proximity sensor and limit switch below also has VIN on 24 V and GND on 0 V. The limit switch signal uses the NC and COM terminals.

**Optocoupler board tags:** both sides use the sensor's name, with `_OPTO_IN` on the 24 V side and `_OPTO_OUT` on the 3.3 V side. For example, `PS_X3_OPTO_IN` and `PS_X3_OPTO_OUT`. The Google Sheet does not list these tags.

## X axis

**Motors to drivers**

| Motor | Terminal | Wire tag | Driver | Driver terminal |
| --- | --- | --- | --- | --- |
| Motor_X | Coil A+ | M_X_A(+) | M_Driver_X | A+ |
| Motor_X | Coil A- | M_X_A(-) | M_Driver_X | A- |
| Motor_X | Coil B+ | M_X_B(+) | M_Driver_X | B+ |
| Motor_X | Coil B- | M_X_B(-) | M_Driver_X | B- |

**Drivers to Ctrl_A and power**

| Driver | PUL- | DIR- | ENA- | Supply | AC1 to V+, AC2 to V- |
| --- | --- | --- | --- | --- | --- |
| M_Driver_X | PA8 (`DRV_X_PUL`) | PD0 (`DRV_X_DIR`) | PD7 (`DRV_X_ENA`) | PSU_1 | `DRV_X_V(+)`, `DRV_X_V(-)` |

**Limit switches**

| Tag | Wire tag | Ctrl_A pin | Contact |
| --- | --- | --- | --- |
| Sensor_L_X1 | `LS_X1_OUT` | PC7 | NC |
| Sensor_L_X2 | `LS_X2_OUT` | PC8 | NC |

**Proximity sensors**

| Tag | Wire tag | Ctrl_A pin | Type |
| --- | --- | --- | --- |
| Sensor_P_X1 | `PS_X1_OUT` | PC1 | NC |
| Sensor_P_X2 | `PS_X2_OUT` | PC2 | NC |
| Sensor_P_X3 | `PS_X3_OUT` | PC3 | NC |

**X encoder:** EB+, EB-, EA+, EA-, VCC and EGND go from M_Driver_X to the encoder plug on Motor_X, under the wire tag `DRV_X_ENCODER`. They do not go to an STM32 pin. The plug pinout is still to be filled in.

## Y axes

**Motors to drivers**

| Motor | Terminal | Wire tag | Driver | Driver terminal |
| --- | --- | --- | --- | --- |
| Motor_Y_A | Coil A+ | M_YA_A(+) | M_Driver_Y_A | A+ |
| Motor_Y_A | Coil A- | M_YA_A(-) | M_Driver_Y_A | A- |
| Motor_Y_A | Coil B+ | M_YA_B(+) | M_Driver_Y_A | B+ |
| Motor_Y_A | Coil B- | M_YA_B(-) | M_Driver_Y_A | B- |
| Motor_Y_B | Coil A+ | M_YB_A(+) | M_Driver_Y_B | A+ |
| Motor_Y_B | Coil A- | M_YB_A(-) | M_Driver_Y_B | A- |
| Motor_Y_B | Coil B+ | M_YB_B(+) | M_Driver_Y_B | B+ |
| Motor_Y_B | Coil B- | M_YB_B(-) | M_Driver_Y_B | B- |

**Drivers to Ctrl_A and power**

| Driver | PUL- | DIR- | ENA- | Supply | AC1 to V+, AC2 to V- |
| --- | --- | --- | --- | --- | --- |
| M_Driver_Y_A | PD12 (`DRV_YA_PUL`) | PD1 (`DRV_YA_DIR`) | PD9 (`DRV_YA_ENA`) | PSU_2 | `DRV_YA_V(+)`, `DRV_YA_V(-)` |
| M_Driver_Y_B | PC6 (`DRV_YB_PUL`) | PD4 (`DRV_YB_DIR`) | PD10 (`DRV_YB_ENA`) | PSU_2 | `DRV_YB_V(+)`, `DRV_YB_V(-)` |

**Limit switches**

| Tag | Wire tag | Ctrl_A pin | Contact |
| --- | --- | --- | --- |
| Sensor_L_Y1 | `LS_Y1_OUT` | PC9 | NC |
| Sensor_L_YA1 | `LS_YA1_OUT` | PC10 | NC |
| Sensor_L_YA2 | `LS_YA2_OUT` | PC11 | NC |
| Sensor_L_YB1 | `LS_YB1_OUT` | PC12 | NC |
| Sensor_L_YB2 | `LS_YB2_OUT` | PD2 | NC |

**Proximity sensors**

| Tag | Wire tag | Ctrl_A pin | Type |
| --- | --- | --- | --- |
| Sensor_P_YA1 | `PS_YA1_OUT` | PC4 | NC |
| Sensor_P_YA2 | `PS_YA2_OUT` | PC5 | NC |
| Sensor_P_YB1 | `PS_YB1_OUT` | PE6 | NC |
| Sensor_P_YB2 | `PS_YB2_OUT` | PE7 | NC |

## Z axes

Motor 1 on each plate is the rivet gun and motor 2 is the spindle, but sensors and limits 1 and 2 belong to the **spindle**, and 3 and 4 to the **rivet gun**.

**Motors to drivers**

| Motor | Terminal | Wire tag | Driver | Driver terminal |
| --- | --- | --- | --- | --- |
| Motor_Z_A_1 | Coil A+ | M_ZA1_A(+) | M_Driver_Z_A_1 | A+ |
| Motor_Z_A_1 | Coil A- | M_ZA1_A(-) | M_Driver_Z_A_1 | A- |
| Motor_Z_A_1 | Coil B+ | M_ZA1_B(+) | M_Driver_Z_A_1 | B+ |
| Motor_Z_A_1 | Coil B- | M_ZA1_B(-) | M_Driver_Z_A_1 | B- |
| Motor_Z_A_2 | Coil A+ | M_ZA2_A(+) | M_Driver_Z_A_2 | A+ |
| Motor_Z_A_2 | Coil A- | M_ZA2_A(-) | M_Driver_Z_A_2 | A- |
| Motor_Z_A_2 | Coil B+ | M_ZA2_B(+) | M_Driver_Z_A_2 | B+ |
| Motor_Z_A_2 | Coil B- | M_ZA2_B(-) | M_Driver_Z_A_2 | B- |
| Motor_Z_B_1 | Coil A+ | M_ZB1_A(+) | M_Driver_Z_B_1 | A+ |
| Motor_Z_B_1 | Coil A- | M_ZB1_A(-) | M_Driver_Z_B_1 | A- |
| Motor_Z_B_1 | Coil B+ | M_ZB1_B(+) | M_Driver_Z_B_1 | B+ |
| Motor_Z_B_1 | Coil B- | M_ZB1_B(-) | M_Driver_Z_B_1 | B- |
| Motor_Z_B_2 | Coil A+ | M_ZB2_A(+) | M_Driver_Z_B_2 | A+ |
| Motor_Z_B_2 | Coil A- | M_ZB2_A(-) | M_Driver_Z_B_2 | A- |
| Motor_Z_B_2 | Coil B+ | M_ZB2_B(+) | M_Driver_Z_B_2 | B+ |
| Motor_Z_B_2 | Coil B- | M_ZB2_B(-) | M_Driver_Z_B_2 | B- |

**Drivers to Ctrl_A and power**

| Driver | PUL- | DIR- | ENA- | Supply | AC1 to V+, AC2 to V- |
| --- | --- | --- | --- | --- | --- |
| M_Driver_Z_A_1 | PB10 (`DRV_ZA1_PUL`) | PD5 (`DRV_ZA1_DIR`) | PD11 (`DRV_ZA1_ENA`) | PSU_3 | `DRV_ZA1_V(+)`, `DRV_ZA1_V(-)` |
| M_Driver_Z_A_2 | PA2 (`DRV_ZA2_PUL`) | PD6 (`DRV_ZA2_DIR`) | PD13 (`DRV_ZA2_ENA`) | PSU_3 | `DRV_ZA2_V(+)`, `DRV_ZA2_V(-)` |
| M_Driver_Z_B_1 | PE5 (`DRV_ZB1_PUL`) | PB12 (`DRV_ZB1_DIR`) | PD14 (`DRV_ZB1_ENA`) | PSU_4 | `DRV_ZB1_V(+)`, `DRV_ZB1_V(-)` |
| M_Driver_Z_B_2 | PB14 (`DRV_ZB2_PUL`) | PB13 (`DRV_ZB2_DIR`) | PD15 (`DRV_ZB2_ENA`) | PSU_4 | `DRV_ZB2_V(+)`, `DRV_ZB2_V(-)` |

**Limit switches**

| Tag | Wire tag | Ctrl_A pin | Contact |
| --- | --- | --- | --- |
| Sensor_L_ZA1 | `LS_ZA1_OUT` | PD3 | NC |
| Sensor_L_ZA2 | `LS_ZA2_OUT` | PD8 | NC |
| Sensor_L_ZA3 | `LS_ZA3_OUT` | PB8 | NC |
| Sensor_L_ZA4 | `LS_ZA4_OUT` | PB11 | NC |
| Sensor_L_ZB1 | `LS_ZB1_OUT` | PB15 | NC |
| Sensor_L_ZB2 | `LS_ZB2_OUT` | PE0 | NC |
| Sensor_L_ZB3 | `LS_ZB3_OUT` | PE1 | NC |
| Sensor_L_ZB4 | `LS_ZB4_OUT` | PE2 | NC |

**Proximity sensors**

| Tag | Wire tag | Ctrl_A pin | Type |
| --- | --- | --- | --- |
| Sensor_P_ZA1 | `PS_ZA1_OUT` | PE8 | NO |
| Sensor_P_ZA2 | `PS_ZA2_OUT` | PE9 | NC |
| Sensor_P_ZA3 | `PS_ZA3_OUT` | PE10 | NO |
| Sensor_P_ZA4 | `PS_ZA4_OUT` | PE11 | NC |
| Sensor_P_ZB1 | `PS_ZB1_OUT` | PE12 | NO |
| Sensor_P_ZB2 | `PS_ZB2_OUT` | PE13 | NC |
| Sensor_P_ZB3 | `PS_ZB3_OUT` | PE14 | NO |
| Sensor_P_ZB4 | `PS_ZB4_OUT` | PE15 | NC |

## Spindles and pumps

| Component | Terminal | Wire tag | Connects to | Terminal |
| --- | --- | --- | --- | --- |
| Spindle_A | U | `SPD_A_U` | S_VFD_A | U |
| Spindle_A | V | `SPD_A_V` | S_VFD_A | V |
| Spindle_A | W | `SPD_A_W` | S_VFD_A | W |
| Spindle_A | PE (Ground) | `SPD_A_PE` | S_VFD_A | PE |
| Spindle_B | U | `SPD_B_U` | S_VFD_B | U |
| Spindle_B | V | `SPD_B_V` | S_VFD_B | V |
| Spindle_B | W | `SPD_B_W` | S_VFD_B | W |
| Spindle_B | PE (Ground) | `SPD_B_PE` | S_VFD_B | PE |
| W_Pump_A | L | `PMP_A_L` | S_VFD_A | FA |
| W_Pump_A | N | `PMP_A_N` | S_VFD_A | T |
| W_Pump_B | L | `PMP_B_L` | S_VFD_B | FA |
| W_Pump_B | N | `PMP_B_N` | S_VFD_B | N |
| S_VFD_A | RS - | `VFD_A_RS(-)` | RS485 module on Ctrl_B | B (-) |
| S_VFD_A | RS + | `VFD_A_RS(+)` | RS485 module on Ctrl_B | A (+) |
| S_VFD_B | RS - | `VFD_B_RS(-)` | RS485 module on Ctrl_B | B (-) |
| S_VFD_B | RS + | `VFD_B_RS(+)` | RS485 module on Ctrl_B | A (+) |

Each spindle VFD takes its 220 V AC supply on R / FB (L) and T (N), with tags `VFD_A_R`, `VFD_A_T`, `VFD_B_R` and `VFD_B_T`.

The RS485 module uses PA9 (TX, CN10-21), PA10 (RX, CN10-33) and PA12 (direction, CN10-12). Both VFDs share one pair of wires, so give each its own address.

The parts list sends the pump A neutral to T but the pump B neutral to N. Both are copied as written, see [open-questions.md](open-questions.md).

## Rivet guns

| Component | Terminal | Wire tag | Ctrl_B pin | Purpose | Connects through |
| --- | --- | --- | --- | --- | --- |
| RVT_A_VFD | SIG / Y5 | `VFD_RVT_A_Y5` | PC0 (CN7-38) | Rivet Gun VFD SIG | Relay module, NO contact to VFD run input |
| RVT_A_VFD | COM | `VFD_RVT_A_COM` | Relay module COM contact | Rivet Gun VFD COM | Other side of the same relay contact |
| SOL_RVT_A_1 | Y2 | `SOL_RVT_A_Y2` | PC2 (CN7-35) | Rivet holder move forward and grabs rivet | Relay module, one channel |
| SOL_RVT_A_2 | Y3 | `SOL_RVT_A_Y3` | OPEN: PC3 or PC4 | Get rivet from chamber | Relay module, one channel |
| SOL_RVT_A_3 | Y4 | `SOL_RVT_A_Y4` | PC1 (CN7-36) | Open chamber | Relay module, one channel |
| Sensor_RVT_A_1 | X0 | `PS_RVT_A_X0` | PB0 (CN7-34) | Rivet gun click detection sensor | Opto-isolator, 3.3 V output side (NC sensor) |
| Sensor_RVT_A_2 | X2 | `PS_RVT_A_X2` | PB1 (CN10-24) | Rivet load full detection sensor | Opto-isolator, 3.3 V output side (NC sensor) |
| RVT_B_VFD | SIG / Y5 | `VFD_RVT_B_Y5` | PC5 (CN10-6) | Rivet Gun VFD SIG | Relay module, NO contact to VFD run input |
| RVT_B_VFD | COM | `VFD_RVT_B_COM` | Relay module COM contact | Rivet Gun VFD COM | Other side of the same relay contact |
| SOL_RVT_B_1 | Y2 | `SOL_RVT_B_Y2` | PC7 (CN10-19) | Rivet holder move forward and grabs rivet | Relay module, one channel |
| SOL_RVT_B_2 | Y3 | `SOL_RVT_B_Y3` | OPEN: PC8 or PC9 | Get rivet from chamber | Relay module, one channel |
| SOL_RVT_B_3 | Y4 | `SOL_RVT_B_Y4` | PC6 (CN10-4) | Open chamber | Relay module, one channel |
| Sensor_RVT_B_1 | X0 | `PS_RVT_B_X0` | PB2 (CN10-22) | Rivet gun click detection sensor | Opto-isolator, 3.3 V output side (NC sensor) |
| Sensor_RVT_B_2 | X2 | `PS_RVT_B_X2` | PB10 (CN10-25) | Rivet load full detection sensor | Opto-isolator, 3.3 V output side (NC sensor) |

The parts list has 3 solenoids per gun and the drawing has 4. The Ctrl_B pin map reserves pins for 4: Y3 is provisionally R_L_Gun on PC3 and PC8, and R_punch has PC4 and PC9.

## Lights and buzzer

Each + terminal is switched to 24 V by one relay channel, and each - terminal goes to 0 V.

| Component | Wire tag | Ctrl_B pin |
| --- | --- | --- |
| IND_RED | `IND_RED_SIG` | PA0 (CN7-28) |
| IND_YELLOW | `IND_YEL_SIG` | PA1 (CN7-30) |
| IND_GREEN | `IND_GRN_SIG` | PA4 (CN7-32) |
| IND_4 | `IND_4_SIG` | PA8 (CN10-23) |
| IND_5 | `IND_5_SIG` | PA7 (CN10-15) |
| Buzzer 1 | `BUZ_1_SIG` | PA6 (CN10-13) |

IND_4 and IND_5 are in the parts list but not in the drawing.

## Secondary pendants

COM of each button goes to 24 V, except for the contacts that go to the safety relay.

| Component | Contact | Wire tag | Connects to |
| --- | --- | --- | --- |
| PEND_1_START | NO | `PEND_1_START` | PB4 (CN10-27) |
| PEND_1_HOLD | NC | `PEND_1_HOLD` | PB5 (CN10-29) |
| PEND_1_ESTOP | NC 1 | `PEND_1_ES` | PB6 (CN10-17) |
| PEND_1_ESTOP | NC 2 | `PEND_1_ES_CH` | Safety relay, terminal open |
| PEND_2_START | NO | `PEND_2_START` | PB7 (CN7-21) |
| PEND_2_HOLD | NC | `PEND_2_HOLD` | PB8 (CN10-3) |
| PEND_2_ESTOP | NC 1 | `PEND_2_ES` | PB9 (CN10-5) |
| PEND_2_ESTOP | NC 2 | `PEND_2_ES_CH` | Safety relay, terminal open |

`PEND_1_ES_CH` and `PEND_2_ES_CH` each need their own pair of wires and must not share the 24 V COM. A two-channel safety relay needs one more NC contact on each button than the parts list shows.

## Relay module

| Load | Channels |
| --- | --- |
| Rivet VFD run | 2 |
| Rivet solenoids | 6 with 3 per gun, 8 with 4 per gun |
| Lights and buzzer | 6 |
| **Total** | **14 or 16** |

The module must accept 3.3 V signals and need 4 mA or less per input.

## Power supplies

| Supply | Feeds | Model |
| --- | --- | --- |
| PSU_1 | M_Driver_X | GUAN YANG GY800W, 70 V 12 A |
| PSU_2 | M_Driver_Y_A, M_Driver_Y_B | GUAN YANG GY800W, 48 V 16 A |
| PSU_3 | M_Driver_Z_A_1, M_Driver_Z_A_2 | Not chosen |
| PSU_4 | M_Driver_Z_B_1, M_Driver_Z_B_2 | Not chosen |

A separate 24 V supply feeds the sensors, and must stay on during an emergency stop.

## Cables (recommendations)

Runs from the control box to the motors are up to 10 m. These sizes came from the design discussion and are not final.

| Run | Cable |
| --- | --- |
| Motor_X, Motor_Y_A, Motor_Y_B | 4-core 1.0 mm² (about 18 AWG), screened, flexible |
| Z motors | 4-core, about 18 AWG, one cable per motor |
| X encoder | Separate screened twisted pair, about 24 AWG |
| 2.2 kW spindles | 4-core 1.5 mm² screened VFD cable is the first choice. The 1.0 mm² screened cable already available can work if it is rated at least 300/500 V for a 220 V spindle and the run is 10 m or less |
| Proximity sensors | 3-core 0.25 to 0.34 mm², screened, flexible |

Use drag-chain rated cable where it moves, and keep sensor and encoder cables away from motor and spindle cables.
