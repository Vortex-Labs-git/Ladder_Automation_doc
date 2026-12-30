# Wiring

The tables follow the wiring tabs of avi's Google Sheet, copied in [sheets](sheets/README.md). The tags are the wire labels, and the parts are in [parts.md](parts.md). Pin choices are explained in the [Ctrl_A](ctrl-a-pins.md) and [Ctrl_B](ctrl-b-pins.md) pin maps.

> [!WARNING]
> Never connect 24 V, a solenoid or a relay coil directly to an STM32 pin. Read [safety.md](safety.md) before wiring, and check [open-questions.md](open-questions.md), because some wiring depends on parts that are not chosen yet.

## How each signal connects

| Signal | Path |
| --- | --- |
| Driver PUL-, DIR-, ENA- | STM32 pin → 74ACT245 buffer with 5 V supply → driver. PUL+, DIR+ and ENA+ go to the 5 V made on the PCB from PSU 7 (12 V), not to an STM32 pin |
| 24 V sensors, limit status contacts, pendant buttons | 24 V side of an opto-isolator → 3.3 V output side → STM32 pin |
| Solenoids, rivet VFD run, lights, buzzer | STM32 pin → relay module → load |
| Spindle VFDs | STM32 USART → 3.3 V RS485 module → both VFDs on one cable |
| E-stop and limit safety contacts | Own wires to the safety relay, never joined to the STM32 circuit |

Every proximity sensor below also has VIN on 24 V and GND on 0 V, both from PSU_5.

Every limit switch is an ME-8111 with two separate contacts. The NO contact goes from 24 V (PSU_5) to the wire tag below, so the signal is on when the limit is hit. Both NC wires of every switch come to the control box, where all 15 contacts are joined in **one series line** to the safety relay, see [safety.md](safety.md#contacts).

**Optocoupler board tags:** both sides use the sensor's name, with `_OPTO_IN` on the 24 V side and `_OPTO_OUT` on the 3.3 V side. For example, `PS_X3_OPTO_IN` and `PS_X3_OPTO_OUT`. The Google Sheet does not list these tags.

## X axis

**Motors to drivers**

| Motor | Terminal | Wire tag | Driver | Driver terminal |
| --- | --- | --- | --- | --- |
| Motor_X | Coil A+ | M_X_A(+) | M_Driver_X | A+ |
| Motor_X | Coil A- | M_X_A(-) | M_Driver_X | A- |
| Motor_X | Coil B+ | M_X_B(+) | M_Driver_X | B+ |
| Motor_X | Coil B- | M_X_B(-) | M_Driver_X | B- |

**Driver signals to Ctrl_A, through the 74ACT245 buffers**

| Driver | Terminal | Wire tag | Ctrl_A pin | Pin type |
| --- | --- | --- | --- | --- |
| M_Driver_X | ENA- | `DRV_X_ENA` | PD7 | GPIO Write (start High) |
| M_Driver_X | DIR- | `DRV_X_DIR` | PD0 | GPIO Write (start High) |
| M_Driver_X | PUL- | `DRV_X_PUL` | PA8 | PWM Output (TIM1_CH1, polarity Low) |

**Driver power**

| Driver | Supply | AC1 to V+, AC2 to V- |
| --- | --- | --- |
| M_Driver_X | PSU_1 | `DRV_X_V(+)`, `DRV_X_V(-)` |

**Limit switches**, read by a timer every 0.1 ms

| Tag | Wire tag | Ctrl_A pin | Contact | Detects |
| --- | --- | --- | --- | --- |
| Sensor_L_X1 | `LS_X1_OUT` | PC7 | NO | X-axis min limit |
| Sensor_L_X2 | `LS_X2_OUT` | PC8 | NO | X-axis max limit |

**Proximity sensors**, on interrupt lines

| Tag | Wire tag | Ctrl_A pin | Interrupt | Type | Detects |
| --- | --- | --- | --- | --- | --- |
| Sensor_P_X1 | `PS_X1_OUT` | PC1 | EXTI1 | NC | X-axis home position |
| Sensor_P_X2 | `PS_X2_OUT` | PC2 | EXTI2 | NC | Gantry at end of bed from start side |
| Sensor_P_X3 | `PS_X3_OUT` | PC3 | EXTI3 | NC | Gantry at end of bed from end side |

**X encoder:** EB+, EB-, EA+, EA-, VCC and EGND go from M_Driver_X to the encoder plug on Motor_X, under the wire tag `DRV_X_ENCODER`. They do not go to an STM32 pin. Follow the plug pinout in the motor and driver manuals.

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

**Driver signals to Ctrl_A, through the 74ACT245 buffers**

| Driver | Terminal | Wire tag | Ctrl_A pin | Pin type |
| --- | --- | --- | --- | --- |
| M_Driver_Y_A | ENA- | `DRV_YA_ENA` | PD9 | GPIO Write (start High) |
| M_Driver_Y_A | DIR- | `DRV_YA_DIR` | PD1 | GPIO Write (start High) |
| M_Driver_Y_A | PUL- | `DRV_YA_PUL` | PD12 | PWM Output (TIM4_CH1, polarity Low) |
| M_Driver_Y_B | ENA- | `DRV_YB_ENA` | PD10 | GPIO Write (start High) |
| M_Driver_Y_B | DIR- | `DRV_YB_DIR` | PD4 | GPIO Write (start High) |
| M_Driver_Y_B | PUL- | `DRV_YB_PUL` | PC6 | PWM Output (TIM3_CH1, polarity Low) |

**Driver power**

| Driver | Supply | AC1 to V+, AC2 to V- |
| --- | --- | --- |
| M_Driver_Y_A | PSU_2 | `DRV_YA_V(+)`, `DRV_YA_V(-)` |
| M_Driver_Y_B | PSU_2 | `DRV_YB_V(+)`, `DRV_YB_V(-)` |

**Limit switches**, read by a timer every 0.1 ms

| Tag | Wire tag | Ctrl_A pin | Contact | Detects |
| --- | --- | --- | --- | --- |
| Sensor_L_Y1 | `LS_Y1_OUT` | PC9 | NO | Y-axis plate impact limit |
| Sensor_L_YA1 | `LS_YA1_OUT` | PC10 | NO | Y_A-axis min limit |
| Sensor_L_YA2 | `LS_YA2_OUT` | PC11 | NO | Y_A-axis max limit |
| Sensor_L_YB1 | `LS_YB1_OUT` | PC12 | NO | Y_B-axis min limit |
| Sensor_L_YB2 | `LS_YB2_OUT` | PD2 | NO | Y_B-axis max limit |

**Proximity sensors**, on interrupt lines

| Tag | Wire tag | Ctrl_A pin | Interrupt | Type | Detects |
| --- | --- | --- | --- | --- | --- |
| Sensor_P_YA1 | `PS_YA1_OUT` | PC4 | EXTI4 | NC | Y_A-axis home position |
| Sensor_P_YA2 | `PS_YA2_OUT` | PC5 | EXTI5 | NC | Y_A-axis end position |
| Sensor_P_YB1 | `PS_YB1_OUT` | PE6 | EXTI6 | NC | Y_B-axis home position |
| Sensor_P_YB2 | `PS_YB2_OUT` | PE7 | EXTI7 | NC | Y_B-axis end position |

## Z axes

On each plate, motor 1 and sensors and limits 1 and 2 belong to the **rivet gun**. Motor 2 and sensors and limits 3 and 4 belong to the **spindle**.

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

**Driver signals to Ctrl_A, through the 74ACT245 buffers**

| Driver | Terminal | Wire tag | Ctrl_A pin | Pin type |
| --- | --- | --- | --- | --- |
| M_Driver_Z_A_1 | ENA- | `DRV_ZA1_ENA` | PD11 | GPIO Write (start High) |
| M_Driver_Z_A_1 | DIR- | `DRV_ZA1_DIR` | PD5 | GPIO Write (start High) |
| M_Driver_Z_A_1 | PUL- | `DRV_ZA1_PUL` | PB10 | PWM Output (TIM2_CH3, polarity Low) |
| M_Driver_Z_A_2 | ENA- | `DRV_ZA2_ENA` | PD13 | GPIO Write (start High) |
| M_Driver_Z_A_2 | DIR- | `DRV_ZA2_DIR` | PD6 | GPIO Write (start High) |
| M_Driver_Z_A_2 | PUL- | `DRV_ZA2_PUL` | PA2 | PWM Output (TIM5_CH3, polarity Low) |
| M_Driver_Z_B_1 | ENA- | `DRV_ZB1_ENA` | PD14 | GPIO Write (start High) |
| M_Driver_Z_B_1 | DIR- | `DRV_ZB1_DIR` | PB12 | GPIO Write (start High) |
| M_Driver_Z_B_1 | PUL- | `DRV_ZB1_PUL` | PE5 | PWM Output (TIM9_CH1, polarity Low) |
| M_Driver_Z_B_2 | ENA- | `DRV_ZB2_ENA` | PD15 | GPIO Write (start High) |
| M_Driver_Z_B_2 | DIR- | `DRV_ZB2_DIR` | PB13 | GPIO Write (start High) |
| M_Driver_Z_B_2 | PUL- | `DRV_ZB2_PUL` | PB14 | PWM Output (TIM12_CH1, polarity Low) |

**Driver power**

| Driver | Supply | AC1 to V+, AC2 to V- |
| --- | --- | --- |
| M_Driver_Z_A_1 | PSU_3 | `DRV_ZA1_V(+)`, `DRV_ZA1_V(-)` |
| M_Driver_Z_A_2 | PSU_3 | `DRV_ZA2_V(+)`, `DRV_ZA2_V(-)` |
| M_Driver_Z_B_1 | PSU_4 | `DRV_ZB1_V(+)`, `DRV_ZB1_V(-)` |
| M_Driver_Z_B_2 | PSU_4 | `DRV_ZB2_V(+)`, `DRV_ZB2_V(-)` |

**Limit switches**, read by a timer every 0.1 ms

| Tag | Wire tag | Ctrl_A pin | Contact | Detects |
| --- | --- | --- | --- | --- |
| Sensor_L_ZA1 | `LS_ZA1_OUT` | PD3 | NO | Z_A rivet plate min limit (top end) |
| Sensor_L_ZA2 | `LS_ZA2_OUT` | PD8 | NO | Z_A rivet plate max limit (bottom end) |
| Sensor_L_ZA3 | `LS_ZA3_OUT` | PB8 | NO | Z_A spindle plate min limit (top end) |
| Sensor_L_ZA4 | `LS_ZA4_OUT` | PB11 | NO | Z_A spindle plate max limit (bottom end) |
| Sensor_L_ZB1 | `LS_ZB1_OUT` | PB15 | NO | Z_B rivet plate min limit (top end) |
| Sensor_L_ZB2 | `LS_ZB2_OUT` | PE0 | NO | Z_B rivet plate max limit (bottom end) |
| Sensor_L_ZB3 | `LS_ZB3_OUT` | PE1 | NO | Z_B spindle plate min limit (top end) |
| Sensor_L_ZB4 | `LS_ZB4_OUT` | PE2 | NO | Z_B spindle plate max limit (bottom end) |

**Proximity sensors**, on interrupt lines

| Tag | Wire tag | Ctrl_A pin | Interrupt | Type | Detects |
| --- | --- | --- | --- | --- | --- |
| Sensor_P_ZA1 | `PS_ZA1_OUT` | PE8 | EXTI8 | NO | Z_A rivet plate home position |
| Sensor_P_ZA2 | `PS_ZA2_OUT` | PE9 | EXTI9 | NC | Z_A rivet plate max travel distance |
| Sensor_P_ZA3 | `PS_ZA3_OUT` | PE10 | EXTI10 | NO | Z_A spindle plate home position |
| Sensor_P_ZA4 | `PS_ZA4_OUT` | PE11 | EXTI11 | NC | Z_A spindle plate max travel distance |
| Sensor_P_ZB1 | `PS_ZB1_OUT` | PE12 | EXTI12 | NO | Z_B rivet plate home position |
| Sensor_P_ZB2 | `PS_ZB2_OUT` | PE13 | EXTI13 | NC | Z_B rivet plate max travel distance |
| Sensor_P_ZB3 | `PS_ZB3_OUT` | PE14 | EXTI14 | NO | Z_B spindle plate home position |
| Sensor_P_ZB4 | `PS_ZB4_OUT` | PE15 | EXTI15 | NC | Z_B spindle plate max travel distance |

**Z lock solenoids**, through a relay module with 3.3 V inputs. The - terminal goes to 0 V of the solenoid supply.

| Component | Wire tag | Ctrl_A pin | Pin type | Purpose |
| --- | --- | --- | --- | --- |
| SOL_LOCK_Z_A_1 | `SOL_LOCK_Z_A_1_SIG` | PA3 | GPIO Write (start OFF = locked) | Z_A rivet gun plate lock, ON = unlocked |
| SOL_LOCK_Z_A_2 | `SOL_LOCK_Z_A_2_SIG` | PC0 | GPIO Write (start OFF = locked) | Z_A spindle plate lock, ON = unlocked |
| SOL_LOCK_Z_B_1 | `SOL_LOCK_Z_B_1_SIG` | PA4 | GPIO Write (start OFF = locked) | Z_B rivet gun plate lock, ON = unlocked |
| SOL_LOCK_Z_B_2 | `SOL_LOCK_Z_B_2_SIG` | PA5 | GPIO Write (start OFF = locked) | Z_B spindle plate lock, ON = unlocked |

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

| Component | Terminal | Wire tag | Ctrl_B pin | Pin type | Purpose | Connects through |
| --- | --- | --- | --- | --- | --- | --- |
| RVT_A_VFD | SIG / Y5 | `VFD_RVT_A_Y5` | PC0 (CN7-38) | GPIO Write (start OFF) | Rivet Gun VFD SIG | Relay module, one channel. Its NO contact closes SIG/Y5 to COM |
| RVT_A_VFD | COM | `VFD_RVT_A_COM` | Relay module COM contact | – | Rivet Gun VFD COM | Other side of the same relay contact |
| SOL_RVT_A_1 | Y2 | `SOL_RVT_A_Y2` | PC2 (CN7-35) | GPIO Write (start OFF) | Rivet holder move forward and grabs rivet | Relay module, one channel |
| SOL_RVT_A_2 | Y3 | `SOL_RVT_A_Y3` | PC3 (CN7-37) | GPIO Write (start OFF) | Get rivet from chamber | Relay module, one channel |
| SOL_RVT_A_3 | Y4 | `SOL_RVT_A_Y4` | PC1 (CN7-36) | GPIO Write (start OFF) | Open chamber | Relay module, one channel |
| SOL_RVT_A_4 | SIG | `SOL_RVT_A_4_SIG` | PC4 (CN10-34) | GPIO Write (start OFF) | Rivet Gun A punch solenoid | Relay module, one channel |
| Sensor_RVT_A_1 | X0 | `PS_RVT_A_X0` | PB0 (CN7-34) | Interrupt (EXTI0) | Rivet gun click detection sensor | Opto-isolator, 3.3 V output side (NO sensor) |
| Sensor_RVT_A_2 | X2 | `PS_RVT_A_X2` | PB1 (CN10-24) | Interrupt (EXTI1) | Rivet load full detection sensor | Opto-isolator, 3.3 V output side (NC sensor) |
| RVT_B_VFD | SIG / Y5 | `VFD_RVT_B_Y5` | PC5 (CN10-6) | GPIO Write (start OFF) | Rivet Gun VFD SIG | Relay module, one channel. Its NO contact closes SIG/Y5 to COM |
| RVT_B_VFD | COM | `VFD_RVT_B_COM` | Relay module COM contact | – | Rivet Gun VFD COM | Other side of the same relay contact |
| SOL_RVT_B_1 | Y2 | `SOL_RVT_B_Y2` | PC7 (CN10-19) | GPIO Write (start OFF) | Rivet holder move forward and grabs rivet | Relay module, one channel |
| SOL_RVT_B_2 | Y3 | `SOL_RVT_B_Y3` | PC8 (CN10-2) | GPIO Write (start OFF) | Get rivet from chamber | Relay module, one channel |
| SOL_RVT_B_3 | Y4 | `SOL_RVT_B_Y4` | PC6 (CN10-4) | GPIO Write (start OFF) | Open chamber | Relay module, one channel |
| SOL_RVT_B_4 | SIG | `SOL_RVT_B_4_SIG` | PC9 (CN10-1) | GPIO Write (start OFF) | Rivet Gun B punch solenoid | Relay module, one channel |
| Sensor_RVT_B_1 | X0 | `PS_RVT_B_X0` | PB2 (CN10-22) | Interrupt (EXTI2) | Rivet gun click detection sensor | Opto-isolator, 3.3 V output side (NO sensor) |
| Sensor_RVT_B_2 | X2 | `PS_RVT_B_X2` | PB10 (CN10-25) | Interrupt (EXTI10) | Rivet load full detection sensor | Opto-isolator, 3.3 V output side (NC sensor) |

Each gun has 4 solenoids, as in the parts sheet. Solenoid 4 is R_punch in the drawing. For Y2, Y3 and Y4 the relay contact closes the terminal to COM of the rivet machine, as its removed PLC did. This COM is not 0 V. The order they switch in is in [rivet-process.md](rivet-process.md). The Y number of solenoid 4 is not known, so its terminal is called SIG.

## Lights and buzzer

Each + terminal is switched to 24 V by one relay channel, and each - terminal goes to 0 V.

| Component | Wire tag | Ctrl_B pin | Pin type |
| --- | --- | --- | --- |
| IND_RED | `IND_RED_SIG` | PA0 (CN7-28) | GPIO Write (start OFF) |
| IND_YELLOW | `IND_YEL_SIG` | PA1 (CN7-30) | GPIO Write (start OFF) |
| IND_GREEN | `IND_GRN_SIG` | PA4 (CN7-32) | GPIO Write (start OFF) |
| IND_4 | `IND_4_SIG` | PA8 (CN10-23) | GPIO Write (start OFF) |
| IND_5 | `IND_5_SIG` | PA7 (CN10-15) | GPIO Write (start OFF) |
| Buzzer 1 | `BUZ_1_SIG` | PA6 (CN10-13) | GPIO Write (start OFF) |

IND_4 and IND_5 are additional lights. They are in the parts list but not in the drawing.

## Secondary pendants

COM of each button goes to 24 V, except for the contacts that go to the safety relay.

| Component | Contact | Wire tag | Connects to | Pin type |
| --- | --- | --- | --- | --- |
| PEND_1_START | NO | `PEND_1_START` | PB4 (CN10-27) | GPIO Read (timer, every 1 ms) |
| PEND_1_HOLD | NC | `PEND_1_HOLD` | PB5 (CN10-29) | Interrupt (EXTI5) |
| PEND_1_ESTOP | NC 1 | `PEND_1_ES` | PB6 (CN10-17) | GPIO Read (timer, every 1 ms) |
| PEND_1_ESTOP | NC 2 | `PEND_1_ES_CH` | Safety relay, terminal open | – |
| PEND_2_START | NO | `PEND_2_START` | PB7 (CN7-21) | GPIO Read (timer, every 1 ms) |
| PEND_2_HOLD | NC | `PEND_2_HOLD` | PB8 (CN10-3) | Interrupt (EXTI8) |
| PEND_2_ESTOP | NC 1 | `PEND_2_ES` | PB9 (CN10-5) | GPIO Read (timer, every 1 ms) |
| PEND_2_ESTOP | NC 2 | `PEND_2_ES_CH` | Safety relay, terminal open | – |

`PEND_1_ES_CH` and `PEND_2_ES_CH` each need their own pair of wires and must not share the 24 V COM. A two-channel safety relay needs one more NC contact on each button than the parts list shows.

## Relay module

| Load | Channels |
| --- | --- |
| Rivet VFD run | 2 |
| Rivet solenoids | 8, 4 per gun |
| Lights and buzzer | 6 |
| **Total** | **16** |

The module must accept 3.3 V signals and need 4 mA or less per input.

## Power supplies

| Supply | Feeds | Model |
| --- | --- | --- |
| PSU_1 | M_Driver_X | GUAN YANG GY800W, 70 V 12 A |
| PSU_2 | M_Driver_Y_A, M_Driver_Y_B | GUAN YANG GY800W, 48 V 16 A |
| PSU_3 | M_Driver_Z_A_1, M_Driver_Z_A_2 | 70 V 12 A, model not chosen |
| PSU_4 | M_Driver_Z_B_1, M_Driver_Z_B_2 | 70 V 12 A, model not chosen |
| PSU_5 | Sensors, limit status contacts, safety relay, secondary pendants | 24 V 10 A, model not chosen |
| PSU_6 | Lights, buzzer, main Pendent | 24 V 10 A, model not chosen |
| PSU 7 | Ctrl_A, 74ACT245 buffers, + side of the driver inputs | 12 V 10 A, converted to 5 V on the PCB |

PSU_5, PSU_6 and PSU 7 must stay on during an emergency stop, see [power.md](power.md#dc-supplies).

## Cables (recommendations)

Runs from the control box to the motors are up to 10 m. These sizes came from the design discussion and are not final.

| Run | Cable |
| --- | --- |
| Motor_X, Motor_Y_A, Motor_Y_B | 4-core 1.0 mm² (about 18 AWG), screened, flexible |
| Z motors | 4-core, about 18 AWG, one cable per motor |
| X encoder | Separate screened twisted pair, about 24 AWG |
| 2.2 kW spindles | 4-core 1.5 mm² screened VFD cable is the first choice. The 1.0 mm² screened cable already available can work if it is rated at least 300/500 V for a 220 V spindle and the run is 10 m or less |
| Proximity sensors | 3-core 0.25 to 0.34 mm², screened, flexible |

Only the punch solenoid and the fired sensor (X0) of each rivet gun need cables to the Z plate. Y2, Y3, Y4 and the load sensor (X2) are in the rivet machine near the controllers, so their cables are short and do not move.

Use drag-chain rated cable where it moves, and keep sensor and encoder cables away from motor and spindle cables.
