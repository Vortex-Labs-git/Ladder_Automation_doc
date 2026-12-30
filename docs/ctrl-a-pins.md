# Ctrl_A pin map (STM32F407VET6)

All 7 motor drivers, 15 proximity sensors, 15 limit switches and 4 Z lock solenoids fit on one STM32F407VET6. The map uses 59 pins and keeps 1 free, and the microSD slot must stay empty. Ctrl_A connects only to the master PC; the external pendants, indicators and buzzers are on Ctrl_B.

## Motor drivers (21 pins)

Each PUL pin has its own hardware timer, so every motor can run at its own speed at the same time.

| Motor | PUL | Timer channel | Alternate function | DIR | ENA |
| --- | --- | --- | --- | --- | --- |
| X | PA8 | TIM1_CH1 | AF1 | PD0 | PD7 |
| Y_A | PD12 | TIM4_CH1 | AF2 | PD1 | PD9 |
| Y_B | PC6 | TIM3_CH1 | AF2 | PD4 | PD10 |
| Z_A_1 (rivet A) | PB10 | TIM2_CH3 | AF1 | PD5 | PD11 |
| Z_A_2 (spindle A) | PA2 | TIM5_CH3 | AF2 | PD6 | PD13 |
| Z_B_1 (rivet B) | PE5 | TIM9_CH1 | AF3 | PB12 | PD14 |
| Z_B_2 (spindle B) | PB14 | TIM12_CH1 | AF9 | PB13 | PD15 |

Each driver has its own ENA pin, so motors can be enabled or released one at a time.

## Proximity sensors (15 pins)

The STM32F407 has 16 interrupt lines for pins, numbered 0 to 15. The line number is the pin number, so PC1 and PE1 cannot both be interrupts. Here every sensor has a different number, and line 0 stays free.

| Sensor | Pin | Interrupt line | Interrupt handler |
| --- | --- | --- | --- |
| P_X1 | PC1 | 1 | EXTI1 |
| P_X2 | PC2 | 2 | EXTI2 |
| P_X3 | PC3 | 3 | EXTI3 |
| P_YA1 | PC4 | 4 | EXTI4 |
| P_YA2 | PC5 | 5 | EXTI9_5 |
| P_YB1 | PE6 | 6 | EXTI9_5 |
| P_YB2 | PE7 | 7 | EXTI9_5 |
| P_ZA1 | PE8 | 8 | EXTI9_5 |
| P_ZA2 | PE9 | 9 | EXTI9_5 |
| P_ZA3 | PE10 | 10 | EXTI15_10 |
| P_ZA4 | PE11 | 11 | EXTI15_10 |
| P_ZB1 | PE12 | 12 | EXTI15_10 |
| P_ZB2 | PE13 | 13 | EXTI15_10 |
| P_ZB3 | PE14 | 14 | EXTI15_10 |
| P_ZB4 | PE15 | 15 | EXTI15_10 |

Sensor and limit switch names follow the Automated Ladder Machine design v1.3 drawing and the [parts list](parts.md).

**On each Z plate, motor 1 and sensors 1 and 2 are the rivet gun. Motor 2 and sensors 3 and 4 are the spindle.** Use this table when writing the stop logic:

| Z unit | Motor | Proximity sensors | Limit switches |
| --- | --- | --- | --- |
| Rivet A | Z_A_1 | P_ZA1, P_ZA2 | L_ZA1, L_ZA2 |
| Spindle A | Z_A_2 | P_ZA3, P_ZA4 | L_ZA3, L_ZA4 |
| Rivet B | Z_B_1 | P_ZB1, P_ZB2 | L_ZB1, L_ZB2 |
| Spindle B | Z_B_2 | P_ZB3, P_ZB4 | L_ZB3, L_ZB4 |

Lines 5 to 9 share one handler, and so do lines 10 to 15. The code still knows which sensor triggered, because each line has its own flag.

## Limit switches (15 pins)

The limit switches cut motor power through the safety relay, with no software involved. The separate NO contact on each switch goes to Ctrl_A, so the PC knows which switch was hit.

| Switch | Pin |
| --- | --- |
| L_X1 | PC7 |
| L_X2 | PC8 |
| L_Y1 | PC9 |
| L_YA1 | PC10 |
| L_YA2 | PC11 |
| L_YB1 | PC12 |
| L_YB2 | PD2 |
| L_ZA1 | PD3 |
| L_ZA2 | PD8 |
| L_ZA3 | PB8 |
| L_ZA4 | PB11 |
| L_ZB1 | PB15 |
| L_ZB2 | PE0 |
| L_ZB3 | PE1 |
| L_ZB4 | PE2 |

A timer reads all 15 every 0.1 ms, because the proximity sensors use 15 of the 16 interrupt lines. The code saves the first switch that changes, then sends its name and the axis position to the PC.

**A closed NO contact means the limit was hit.** A broken signal wire reads as “not hit”, so Ctrl_A cannot notice it, but the NC line still cuts the power. If any limit input switches on, Ctrl_A stops all pulses and reports that switch, even if the relay still has power on.

PC7 to PC12, PD2, PD3 and PD8 go to the microSD slot on some boards. **Never insert a card**, because it would disturb these inputs.

## Z lock solenoids (4 pins)

| Solenoid | Plate | Pin |
| --- | --- | --- |
| SOL_LOCK_Z_A_1 | Z_A rivet gun | PA3 |
| SOL_LOCK_Z_A_2 | Z_A spindle | PC0 |
| SOL_LOCK_Z_B_1 | Z_B rivet gun | PA4 |
| SOL_LOCK_Z_B_2 | Z_B spindle | PA5 |

**Pin off = locked, pin on = unlocked**, so the plate stays locked during reset and in a power cut. Use GPIO output push-pull, start level Low, with a 10 kΩ pull-down on each pin.

- PA4 and PA5 accept only 3.3 V. Drive the solenoids through a relay module with 3.3 V inputs that switches on with a high signal, never one that pulls its inputs up to 5 V.
- Order: driver on, wait, unlock, move Z, stop, lock. Times are in [safety.md](safety.md#z-axes-can-drop).

## Serial and debug (4 pins)

| Signal | Pin | Setting | Connects to |
| --- | --- | --- | --- |
| Serial TX | PA9 | USART1_TX, AF7 | RX of the USB-serial adapter |
| Serial RX | PA10 | USART1_RX, AF7 | TX of the USB-serial adapter |
| SWDIO | PA13 | Serial Wire | ST-LINK |
| SWCLK | PA14 | Serial Wire | ST-LINK |

By decision there is no wire from Ctrl_B or from the safety relay to Ctrl_A. Hold and emergency stop status reach Ctrl_A only as serial messages from the PC, so the firmware needs these rules:

- **Lost link:** the PC sends a short “alive” message every 50 ms. If none arrives for 200 ms, Ctrl_A slows the motors to a stop by itself.
- **After an emergency stop:** the relay cuts the power by itself, but Ctrl_A cannot see it. The PC must tell Ctrl_A to stop sending pulses and require homing.

## Z homing and travel

Each Z unit has an upper sensor just below its top position and a lower sensor at its deepest allowed position. Both positions are adjustable. When the upper sensor is triggered, the plate is out of the critical zone.

| Z unit | Motor | Upper sensor (home), NO | Lower sensor (deepest point), NC |
| --- | --- | --- | --- |
| Rivet A | Z_A_1 | P_ZA1 (PE8) | P_ZA2 (PE9) |
| Spindle A | Z_A_2 | P_ZA3 (PE10) | P_ZA4 (PE11) |
| Rivet B | Z_B_1 | P_ZB1 (PE12) | P_ZB2 (PE13) |
| Spindle B | Z_B_2 | P_ZB3 (PE14) | P_ZB4 (PE15) |

At start, before X or Y may move:

1. Read the upper sensor of each Z unit.
2. If it is not triggered, move the plate up until it triggers, then stop.
3. X and Y may move only when all four upper sensors are triggered.

To drill or rivet, stop X and Y, move the plate down to its target, then move it up until the upper sensor triggers again. If the lower sensor triggers on the way down, stop at once.

### Proposed safety checks

A broken wire is safe on both sensors. The NO upper sensor then reads “not up”, so X and Y stay locked. The NC lower sensor then reads “deepest point”, so the plate stops. These checks cover the remaining faults, such as a sensor stuck on:

- **Test at start:** if the upper sensor is already triggered, move down a few millimetres and check that it releases. Then move up until it triggers, and set that point as Z zero. If it never releases, report a sensor fault and keep X and Y locked.
- **Test on every cycle:** the upper sensor must release when the plate goes down. If it does not, stop and report a fault.
- **Two conditions for X and Y:** the upper sensor is triggered, and the step count says the plate is at or above Z zero.

**Decided by avi:** no separate travel limit for homing. If the upper sensor never triggers, the plate reaches the top limit switch, which causes an emergency stop. Home slowly for this reason.

The upper sensor must stay triggered all the way from its position to the top, so the metal target has to be long enough.

## Free pins for more sensors

One pin stays free, PB1. More signals need Ctrl_B or an I/O expander.

| Free pins | Note |
| --- | --- |
| PB1 | 5 V tolerant. Proposed for the /OE pins of the driver buffers |

Reading them 10,000 times a second (every 0.1 ms) is fast enough. At 25 mm/s, an axis moves only 0.0025 mm between two reads. Keep the interrupt lines for homing sensors and use the timer for sensors that only confirm a position.

### Pins to leave alone

Apart from the microSD pins, the map avoids pins used by onboard parts on four common F407VET6 boards: STM32 F4VE V2.0, FK407M1, VCC-GND mini and STM32F4XX-M.

| Pins | Used on at least one of these boards by |
| --- | --- |
| PA0, PA15, PE3, PE4 | Buttons (PA15 is also a flash chip select) |
| PA1, PA6, PA7, PB9, PC13 | LEDs |
| PB0, PB3, PB4, PB5 | Flash memory chip |
| PB6, PB7 | EEPROM chip |
| PC7 to PC12, PD2, PD3, PD8 | microSD slot (used here for limit switches, keep the slot empty) |
| PA11, PA12 | USB port |
| PB2 | BOOT1 |
| PC14, PC15 | Clock crystal |

The map does use pins that go to the LCD connector on some boards, so do not plug in an LCD.

## Wiring rules

**Drivers: use 74ACT245 buffers, not 74HCT245.** avi chose the buffers for now. The YKD2608MH manual asks for 4 to 5 V on its inputs and lists 220 Ω inside each one. That works out to about 16 mA per signal at 5 V. The 74ACT245 is rated for 24 mA per output, while the 74HCT245 is specified at only 6 mA.

```
STM32 pin (3.3 V) → 74ACT245 (5 V supply) → PUL−, DIR−, ENA−
5 V supply → PUL+, DIR+, ENA+
```

- Three 74ACT245 chips cover the 21 signals.
- Fit a 10 kΩ pull-up to 3.3 V on every buffer input. The STM32 pins float during reset, and this keeps all driver inputs off.
- PUL is active low: the pin rests high and pulses low.
- **Never connect PUL−, DIR− or ENA− directly to an STM32 pin.** At low, the pin would sink about 16 mA per signal, up to 21 signals at once. At high, 3.3 V against the 5 V on the + side may not switch the driver input fully off.
- **ENA low releases the motor**, according to the YKD2608MH manual. Never pull a Z ENA low while that Z axis is up, because the head can drop.

**Start-up (proposed).** The STM32 pins float during power-up and reset, so three things keep the drivers quiet:

1. The 10 kΩ pull-ups hold every buffer input high, so no step pulse is sent.
2. Join the /OE pins of the three buffers, fit a 10 kΩ pull-up to 5 V, and drive them from PB1, set as open-drain. The buffers stay off until the firmware has set all driver pins high and pulls /OE low. This also covers the 5 V supply rising before the 3.3 V supply, and a reset or a firmware upload.
3. Start Ctrl_A first. PSU_1 to PSU_4 get power only after the emergency stop circuit is reset.

With the driver inputs off, the motor gets no pulses, but a powered driver still holds its position. This is what the Z axes need. It does not release the motor.

| Driver | Motors | PUL and DIR input | Shortest pulse | ENA low |
| --- | --- | --- | --- | --- |
| YKD2608MH-DK | Y_A, Y_B and all four Z | 4 to 5 V, about 16 mA | More than 2.5 µs | Motor released |
| ZDM-2HA865 | X | To confirm | To confirm | To confirm |

Use pulses of at least 5 µs, set DIR at least 5 µs before the first pulse, and set ENA at least 5 µs before DIR.

**Sensors: use opto-isolator boards.** Never connect 24 V to an STM32 pin.

```
24 V sensor → opto-isolator input | opto-isolator output (3.3 V side) → STM32 pin
```

- Power the output side from 3.3 V and fit a pull-up to 3.3 V on each signal.
- Give every sensor and switch its own opto-isolator channel.

**PNP sensors.** The 4 Z home sensors are SN04-P (PNP NO) and the other 11 are SN04-P2 (PNP NC). A PNP sensor puts +24 V on its signal wire while it is on.

| Fault on the signal wire | PNP | NPN |
| --- | --- | --- |
| Wire broken | Reads off | Reads off |
| Wire touches the frame (0 V) | Reads off, and a 24 V fuse may blow | **Reads on** |

With NPN, a home sensor wire that touches the frame would wrongly read as “plate at home” and unlock X and Y. The 24 V optocoupler inputs must have their common on 0 V. Use a steel target: the 4 mm range is for steel, and aluminium usually gives less than half.

If P_X2 and P_X3 will prove that the gantry is clear of the bed before it rotates, use normally open sensors for those two. A broken wire on a normally closed sensor would wrongly read as “clear”.

**Limit switches (ME-8111): NC contact for the relay, NO contact for Ctrl_A.** Never join the safety relay circuit to the STM32 circuit.

```
NC contact, all 15 in series → safety relay → K1, K2 cut motor and VFD power
24 V → NO contact → opto-isolator → STM32 pin → PC log
```

- Never give each NC contact its own 24 V and join the outputs. That is a parallel line, and one hit switch would not cut the power. See [safety.md](safety.md#contacts).
- Power the STM32 and the 24 V sensor supply from a source that stays on during an emergency stop. Otherwise the board cannot report which switch was hit.

## CubeIDE settings

- **Chip:** STM32F407VETx.
- **Debug:** SYS → Debug → Serial Wire.
- **Crystal:** read the value printed on your board. It is 8 MHz on some boards and 25 MHz on others.
- **PUL pins:** PWM Generation on the channel in the table, polarity Low.
- **DIR and ENA pins:** output push-pull, start level High.
- **Proximity sensor pins:** external interrupt mode. With an active-low opto-isolator board, use the rising edge for the 11 NC sensors and the falling edge for the 4 NO sensors (P_ZA1, P_ZA3, P_ZB1, P_ZB3).
- **Timer clock at 168 MHz:** TIM1 and TIM9 run at 168 MHz, and TIM2, TIM3, TIM4, TIM5 and TIM12 at 84 MHz.
- **Interrupt priority:** proximity sensors 1, pulse timers 2, serial 5.

Input levels with an active-low opto-isolator board:

| Input | Pin low | Pin high |
| --- | --- | --- |
| Limit switches (NO) | Limit hit | Normal, or broken wire |
| 11 NC proximity sensors | No metal detected | Triggered or broken wire |
| 4 NO upper Z sensors | Plate is up | Plate is not up, or broken wire |

Set the limit switch pins as plain inputs.

In the sensor interrupt, stop the motor and save the step count first, then read the pin again. Spindle VFD noise can cause false triggers.

## Confirm before wiring

The details and the reasons are in [open-questions.md](open-questions.md).

- [ ] Exact F407VET6 board: a photo or shop link is enough to check its onboard parts and headers.
- [ ] Proximity sensors: check that the SN04-P2 label says PNP NC, and that the opto-isolator board takes PNP inputs.
- [ ] X driver (ZDM-2HA865): input voltage and ENA behaviour. Its manual could not be opened.
- [ ] Y and Z driver labels: the figures here come from the base YKD2608MH manual, not the DK version.
- [ ] ENA polarity of the X driver: which level releases the motor.

## Sources

- Pin functions and timers: [ST pin data for STM32F407V](https://github.com/STMicroelectronics/STM32_open_pin_data)
- 5 V tolerance: [STM32F407 datasheet](https://www.cse.chalmers.se/edu/resources/mop/documents/STM32F407-Datasheet.pdf)
- Boards: [STM32 F4VE V2.0](https://stm32-base.org/boards/STM32F407VET6-STM32-F4VE-V2.0.html), [FK407M1](https://stm32-base.org/boards/STM32F407VET6-FK407M1-V1.0.html), [VCC-GND mini](https://stm32-base.org/boards/STM32F407VET6-VCC-GND-Small), [STM32F4XX-M](https://stm32-base.org/boards/STM32F407VET6-STM32F4XX-M)
- Driver inputs: [YKD2608MH manual](https://cnc-tehnologi.ru/files/ykd2608mh_en.pdf)
- Buffers: [SN74ACT245](https://ti.com/lit/pdf/SCAS452), [SN74HCT245](https://ti.com/document-viewer/SN54HCT245/datasheet/GUID-BE0C73AB-EB2C-4038-8CC6-22AAE1B27492)
