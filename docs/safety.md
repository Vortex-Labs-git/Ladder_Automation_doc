# Safety

How the machine stops, and the rules to follow before wiring or powering it. This is a design record, not a certified safety assessment. Have a qualified electrician check the mains and emergency stop wiring before first power-on.

## What is decided and what is not

| Decided | Recommended, not yet confirmed |
| --- | --- |
| The emergency stop cuts power on the AC side | A two-channel safety relay with contactors K1 and K2, not a plain relay module |
| Pendant e-stops and all 15 limit switches trigger it | Three NC contacts on each e-stop button |
| Limit switches also report to Ctrl_A | Relay status input to Ctrl_B (PB12) |
| No relay status wire to Ctrl_A | Power-off brakes on the Z axes |

## Emergency stop

```mermaid
flowchart LR
    ES["E-stop buttons<br/>main and 2 secondary pendants"] ==> SR
    LS["15 limit switches"] ==> SR["Safety relay<br/>two channels, manual reset"]
    SR ==> K["Contactors K1 + K2<br/>in series"]
    AC["AC supply"] --> K
    AC --> CTRL["24 V control supply<br/><b>stays on</b>"]
    K --> PSU["Motor power supplies<br/>7 stepper drivers"]
    K --> VFD["Rivet and spindle VFDs<br/>water pumps"]
    CTRL --> BRD["Ctrl_A, Ctrl_B, sensors,<br/>safety relay, red light, buzzer"]
```

The diagram shows the recommended circuit. Drawing v1.3 shows an "Emergency Stop relay module" that cuts the AC side directly.

- **Why not a plain relay module:** the current surge from the power supplies and VFDs can weld its contacts shut, and then the stop does not work. Two contactors in series still cut the power if one of them sticks.
- **Why the controls stay on:** the boards must still report which button or limit caused the stop. The PC needs its own supply ahead of the contactors too.
- **No software in the loop:** no board, PC or serial link may be needed for the stop to work.
- **Main pendant:** drawing v1.3 also lists the emergency stop among the ESP32 inputs. Wire the button itself directly to the safety relay. The ESP32 may read a separate contact for display only.
- **Reset:** resetting the relay must not start any movement. The operator clears the fault, then the machine homes again.

## Contacts

| Device | For the safety relay | For status | Total |
| --- | --- | --- | --- |
| Limit switch, ME-8111 | 1 NC | 1 NO to Ctrl_A | 1 NC + 1 NO |
| Secondary pendant e-stop | 2 NC | 1 NC to Ctrl_B | 3 NC |
| Main pendant e-stop | 2 NC | Optional | 2 NC or more |

The limit switches are ME-8111, chosen by avi. The wiring uses one NC and one NO contact of each. The e-stop rows are for a two-channel safety relay, and the parts list shows only 2 NC contacts on each pendant e-stop.

**All 15 NC contacts go in one series line.** The switches are not joined inside the machine: both NC wires of each switch come to the control box, and the terminals are linked there.

```mermaid
flowchart LR
    P["24 V"] --> A["L_X1 NC"] --> B["L_X2 NC"] --> C["... 12 more NC ..."] --> D["L_ZB4 NC"] --> R["Safety relay"] --> K["K1 + K2"]
```

- **Only the first NC contact gets 24 V.** Each next one is fed by the one before it. If every NC had its own 24 V and the outputs were joined, one hit switch would not cut the power.
- Every NO contact gets 24 V directly, and its other side goes to its own optocoupler channel.
- With one NC per switch, the limit line has one channel. A short circuit in that cable can hide a limit hit, so the safety relay needs an input that accepts one channel. avi says the switch is 2 NO + 2 NC. If that means two separate NC contacts (8 screw terminals), a second line in the same way gives two channels.
- A broken NO wire is not noticed. The power is still cut, but the log cannot name the switch, so test all 15 regularly.
- **Travel:** the ME-8111 switches after about 1.5 mm and allows about 4 mm more, according to [DigiKey](https://www.digikey.co.uk/en/products/detail/moujen/ME-8111/14008414). An axis that coasts further after the power cut can damage it. Recommended: a rubber stop that takes the load within that 4 mm, or a roller lever switch such as the ME-8108 on X and Y.

- With NC contacts, a broken wire reads the same as a pressed button or a hit limit.
- Never join the safety relay circuit to the STM32 circuit. Each status contact needs its own pair of wires.

## What happens after a stop

1. The relay cuts the motor and VFD power.
2. For a limit, Ctrl_A sees the NO contact close, stops all pulses and reports the switch and the axis position. For a pendant e-stop, Ctrl_B reports which button was pressed.
3. The PC tells Ctrl_A to stop pulses and mark every axis as not homed, and tells Ctrl_B to switch its outputs off.
4. The machine must home again before any job.

**Known gap:** by decision, Ctrl_A has no wire from the safety relay. If power is cut and the PC is frozen, Ctrl_A does not know. The lost-link rule covers part of this: Ctrl_A stops by itself after 200 ms without a message from the PC. The relay status input to Ctrl_B is recommended because it lets the PC notice any power cut, not only one from a secondary pendant or a limit.

## Hold is not an emergency stop

Hold travels Ctrl_B → PC → Ctrl_A over serial. It works only while the PC and its scripts are running. Use the e-stop when someone is in danger.

## X, Y and Z interlock

- X and Y may move only when all four upper Z sensors are triggered.
- The upper sensors are NO, so a broken wire reads as "plate not up" and X and Y stay locked.
- The lower sensors are NC, so a broken wire reads as "deepest point" and the plate stops going down.
- Y_A and Y_B can collide in the middle. The software keeps a minimum gap, and limit switch L_Y1 is the backup.

## Z axes can drop

Each spindle plate weighs about 20 kg and rides on a T10 leadscrew with 8 mm lead. That is steep enough for the plate to slide down when the driver has no power, **and an emergency stop removes that power**.

- **Recommended:** a 24 V power-off (spring-applied) brake of 1 to 2 Nm on each Z axis that can drop. It locks when power is lost. A "power-on" brake does the opposite.
- The emergency stop must cut the brake's 24 V directly.
- To start, enable the driver, wait about 200 ms, then release the brake. To stop, lock the brake, wait about 200 ms, then disable the driver.
- avi chose 4 lock solenoids for this job, one per Z plate, on Ctrl_A pins PA3, PC0, PA4 and PA5. Their type is open, see question 3 in [open-questions.md](open-questions.md).
- A lock must hold when power is lost, and catch the plate at any height. A pin that drops into a hole catches it only at the holes.
- Until brakes are fitted, never put hands under a raised plate, and support it before cutting power.

## Rivet guns

Feed the solenoids from a 24 V supply that the emergency stop cuts, but first check that no part can fall or let go when they lose power.

## Before wiring

- [ ] Safety relay chosen, and switches bought with enough NC contacts.
- [ ] No 24 V, solenoid or relay coil goes directly to an STM32 pin.
- [ ] A flyback diode on every 24 V DC solenoid, relay coil and brake that does not already have one.
- [ ] microSD slot on Ctrl_A empty, because limit switches use its pins.
- [ ] Spindle bodies and machine frame connected to protective earth.

## Before the first job

- [ ] Press every e-stop button and trip every limit switch, one at a time. Each must cut the power, and the log must name the right one.
- [ ] Unplug each sensor and limit switch in turn, and check that the machine reacts safely.
- [ ] Cut the power with each Z plate raised, and check that it does not fall. Keep clear while testing.
- [ ] Unplug the USB cable of Ctrl_A during a slow move, and check that the motors stop.
- [ ] Reset after a stop, and check that nothing moves by itself.
