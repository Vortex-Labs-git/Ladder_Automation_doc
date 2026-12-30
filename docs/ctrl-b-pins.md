# Ctrl_B pin map (NUCLEO-L073RZ)

Everything the parts list puts on Ctrl_B fits on the NUCLEO-L073RZ, with 4 solenoids per rivet gun. It needs 29 of the 43 usable pins, one proposed signal makes 30, and 13 stay free. Ctrl_B connects only to the master PC, with no wire to Ctrl_A.

## Rivet guns (14 pins)

The Connector column gives the position on the board’s two long outer pin rows, CN7 and CN10. For example, CN7-38 is pin 38 of CN7.

| Signal in drawing | Wire tag (x = A or B) | Setup A pin | Connector | Setup B pin | Connector | Direction |
| --- | --- | --- | --- | --- | --- | --- |
| R_VFD run | VFD_RVT_x_Y5 | PC0 | CN7-38 | PC5 | CN10-6 | Output |
| R_L_chamber | SOL_RVT_x_Y4 | PC1 | CN7-36 | PC6 | CN10-4 | Output |
| R_L_handle | SOL_RVT_x_Y2 | PC2 | CN7-35 | PC7 | CN10-19 | Output |
| R_L_Gun | SOL_RVT_x_Y3 | PC3 | CN7-37 | PC8 | CN10-2 | Output |
| R_punch, solenoid 4 | SOL_RVT_x_4_SIG | PC4 | CN10-34 | PC9 | CN10-1 | Output |
| RVT_1, gun click | PS_RVT_x_X0 | PB0 | CN7-34 | PB2 | CN10-22 | Input |
| RVT_2, rivet load full | PS_RVT_x_X2 | PB1 | CN10-24 | PB10 | CN10-25 | Input |

- **Outputs:** all 10 go through a relay module, one relay each: 2 for the VFD run signals and 8 for the solenoids.
- **Order and timing:** see [rivet-process.md](rivet-process.md).
- **VFD signal:** the relay contact closes SIG/Y5 to COM of the rivet VFD. The process note calls this "VFD off", so test whether closing it stops or starts the VFD before the first run. Speed is set on the VFD itself.
- **Sensors:** RVT_1 is a normally open (NO) magnetic switch that shorts to COM when the rivet is fired, so a broken wire reads as "not fired". RVT_2 is normally closed (NC), so a broken wire reads as triggered.

Each gun has 4 solenoids, as in the parts sheet and drawing v1.3. Solenoid 4 is R_punch. The parts list describes Y4 as “open chamber”, which matches R_L_chamber. Matching Y2 to R_L_handle and Y3 to R_L_Gun is an assumption, but it affects only the names, not the pins.

## Spindle VFDs over RS485 (3 pins)

Both spindle VFDs share one RS485 cable, so three pins control both. Give each VFD its own address, for example 1 and 2.

| Signal | Pin | Connector | Setting | Connects to |
| --- | --- | --- | --- | --- |
| RS485 TX | PA9 | CN10-21 | USART1_TX, AF4 | DI of the RS485 module |
| RS485 RX | PA10 | CN10-33 | USART1_RX, AF4 | RO of the RS485 module |
| RS485 direction | PA12 | CN10-12 | USART1_DE, AF4 | DE and /RE, joined together |

The chip switches PA12 by itself while it sends, so the code does not have to time it.

The water pumps need no Ctrl_B pin. The parts list powers each pump through the FA relay terminal of its spindle VFD. Set that VFD relay to close while the spindle runs, and check that its contact rating covers the pump.

## External pendants (6 pins)

| Signal | Wire tag (n = 1 or 2) | Contact | Pendant 1 pin | Connector | Pendant 2 pin | Connector |
| --- | --- | --- | --- | --- | --- | --- |
| Start | PEND_n_START | NO | PB4 | CN10-27 | PB7 | CN7-21 |
| Hold | PEND_n_HOLD | NC | PB5 | CN10-29 | PB8 | CN10-3 |
| E-stop status | PEND_n_ES | NC | PB6 | CN10-17 | PB9 | CN10-5 |

The e-stop buttons cut power through the safety relay, with no software involved. PB6 and PB9 only tell the PC which button was pressed.

Hold goes over serial: Ctrl_B → master PC → Ctrl_A. It works only while the PC and its Python script are running, so use the e-stop, not hold, when someone is in danger.

## Lights and buzzer (6 pins)

| Signal | Wire tag | Pin | Connector |
| --- | --- | --- | --- |
| Red light | IND_RED_SIG | PA0 | CN7-28 |
| Yellow light | IND_YEL_SIG | PA1 | CN7-30 |
| Green light | IND_GRN_SIG | PA4 | CN7-32 |
| Buzzer | BUZ_1_SIG | PA6 | CN10-13 |
| Indicator 5 | IND_5_SIG | PA7 | CN10-15 |
| Indicator 4 | IND_4_SIG | PA8 | CN10-23 |

All 6 outputs are used. Lights 4 and 5 are additional and not in the drawing.

## Proposed signal, not in the drawing (1 pin)

This is a suggestion and still needs a decision. If it is not wanted, PB12 becomes a free pin.

| Signal | Pin | Connector | Direction | Connects to |
| --- | --- | --- | --- | --- |
| Relay status | PB12 | CN10-16 | Input | Status contact of the safety relay |

- **Relay status:** Ctrl_B learns that power was cut and turns its outputs off, so nothing restarts by itself when power returns. It also reports the cut to the PC, which must tell Ctrl_A to stop sending pulses and require homing.

## Free pins for extras (13 pins)

| Free pins | Connector | Note |
| --- | --- | --- |
| PB13, PB14, PB15 | CN10-30, CN10-28, CN10-26 | Use these first, inputs or outputs |
| PA11, PB3, PB11 | CN10-14, CN10-31, CN10-18 | Inputs or outputs |
| PC10, PC11, PC12, PD2 | CN7-1, CN7-2, CN7-3, CN7-4 | Inputs or outputs, side by side |
| PA15 | CN7-17 | Input or output |
| PA5 | CN10-11 | Also drives the green LED. 3.3 V only |
| PC13 | CN7-23 | Also the blue button. Use it last, as an input |

### Pins to leave alone

| Pins | Used by |
| --- | --- |
| PA2, PA3 | USB serial to the PC, through the board’s ST-LINK |
| PA13, PA14 | ST-LINK programming and debug |
| PC14, PC15 | 32 kHz clock crystal |
| PH0, PH1 | Main clock input |

## Wiring rules

**Inputs: use opto-isolator boards.** Never connect 24 V to an STM32 pin.

```
24 V sensor or button → opto-isolator input | opto-isolator output (3.3 V side) → STM32 pin
```

- Power the output side from 3.3 V and fit a pull-up to 3.3 V on each signal.
- PA0, PA4 and PA5 are 3.3 V only. The other pins in this map accept 5 V as digital inputs.
- Wire hold, e-stop status and relay status so that a broken wire reads as “stop”.
- Use a separate contact on each e-stop button for the status signal. A two-channel safety relay needs 2 NC contacts of its own, so each button needs 3 contacts. The parts list shows 2, with one shared 24 V common. Never join the safety relay circuit to the STM32 circuit.

**Outputs: use the relay module.** Never connect a solenoid, light, buzzer or relay coil directly to an STM32 pin.

```
PC0, PC5 → relay module → contact between SIG and COM of the rivet VFD
PC1 to PC3, PC6 to PC8 → relay module → contact between Y2, Y3 or Y4 and COM of the rivet machine
PC4, PC9 → relay module → solenoid supply → punch solenoid
PA0, PA1, PA4, PA6, PA7, PA8 → relay module → 24 V to the + wire of the light or buzzer
```

- Check that the relay module works with 3.3 V signals and needs 4 mA or less per input. Many modules are made for 5 V signals and may not switch off fully from 3.3 V. All STM32 pins together can supply at most 90 mA.
- Fit a 10 kΩ resistor on every output, because the pins float during reset. Use a pull-down to GND if the module switches on with a high signal, or a pull-up to 3.3 V if it switches on with a low signal. PA12 always gets a pull-down.
- Power the relay coils from their own supply, not from the Nucleo’s 5 V pin.
- Use the normally open (NO) relay contacts, so a relay without power leaves its load off.
- The lights and buzzer share 0 V, so switch their + wire. Use relays, not the common MOSFET boards that switch the − wire.
- Fit a flyback diode across every 24 V DC solenoid and relay coil, unless the board already has one.
- Feed the solenoids from a 24 V supply that the emergency stop cuts, after checking that no part can fall or let go. Feed the red light and buzzer from the supply that stays on.

**RS485: use a 3.3 V module**, such as one with the MAX3485 chip.

- Use shielded twisted-pair cable, run from the module to one VFD and then to the other.
- Fit 120 Ω at both ends of the cable.
- Keep it away from the motor and spindle power cables.

## CubeIDE settings

- **Board:** choose NUCLEO-L073RZ in the Board Selector and accept the default setup. That reserves the serial, debug, LED and button pins.
- **Clock:** HSI16 with the PLL (×4, ÷2) gives 32 MHz, the chip’s maximum.
- **Serial to the PC:** USART2 on PA2 and PA3, AF4, 115200 baud, 8N1. Receive with DMA and idle-line detection.
- **RS485:** USART1 in asynchronous mode with hardware flow control set to RS485, and DE polarity High. Copy the baud rate and parity from the VFD manual.
- **Output pins:** push-pull, no pull. Start level is the module’s off level: Low for a high-trigger module, High for a low-trigger one.
- **Input pins:** hold, relay status and rivet sensors in external interrupt mode. Read start and e-stop status with a 1 ms timer. With opto-isolators that pull the pin low while the sensor is on, RVT_2 (NC) triggers on the rising edge and RVT_1 (NO) on the falling edge.
- **Interrupt lines:** every input here has a different pin number, so any of them can be an interrupt.

| Handler | Lines | Inputs |
| --- | --- | --- |
| EXTI0_1 | 0, 1 | Rivet sensors, setup A |
| EXTI2_3 | 2, 3 | RVT_1, setup B |
| EXTI4_15 | 4 to 15 | RVT_2 of setup B, pendants, relay status |

- **Interrupt priority:** this chip has only four levels, 0 to 3. Use 0 for EXTI4_15, 1 for the other sensors, 2 for serial and 3 for the timer.

When hold is pressed, send the hold message to the PC before any other waiting message. Read the other inputs twice before accepting a change, because spindle VFD noise can cause false triggers. Start should only send a request to the PC, never switch an output directly.

## Confirm before wiring

The details and the reasons are in [open-questions.md](open-questions.md).

- [ ] Indicators: 6 outputs as in the parts list, or 5 as in the drawing.
- [ ] Proposed signal: keep or drop relay status.
- [ ] Rivet VFD model: whether one run/stop signal is enough.
- [ ] Spindle VFD model: that it supports RS485, plus its address, baud rate and parity settings.
- [ ] Relay module: model, 3.3 V input, high or low trigger, and contact rating.
- [ ] Rivet sensor type: RVT_2 is NPN or PNP. RVT_1 is a magnetic switch with a resistor, so check that it switches the opto-isolator fully.
- [ ] Solenoids: voltage and current.
- [ ] E-stop buttons: 3 contacts each, 2 NC for the safety relay and 1 for Ctrl_B.
- [ ] CubeIDE: enter this map in a project once. The pins were checked against ST’s data files, not in CubeIDE itself.

## Sources

- Pin functions: [ST pin data for STM32L073R](<https://raw.githubusercontent.com/STMicroelectronics/STM32_open_pin_data/master/mcu/STM32L073R(B-Z)Tx.xml>)
- Voltage and current limits: [STM32L073 datasheet](https://pdf.direnc.net/upload/stm32l073rzt6-smd-32-bit-32mhz-mikrodenetleyici-lqfp-64-datasheet.pdf)
- Connector positions and reserved pins: [ST Nucleo-64 user manual UM1724](https://www.st.com/resource/en/user_manual/DM00105823-.pdf)
- RS485 chip: [MAX3485](https://www.analog.com/en/MAX3485)
- The other board: [Ctrl_A pin map](ctrl-a-pins.md)
- Signal names and wire tags: Automated Ladder Machine design v1.3 drawing and the [parts list](parts.md)
