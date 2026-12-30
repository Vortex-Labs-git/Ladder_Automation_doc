# Rivet gun process

How one rivet gun loads and fires a rivet. It comes from avi's note, [rivet_machine_process.jpeg](rivet_machine_process.jpeg). Both guns work the same way. Pins are in the [Ctrl_B pin map](ctrl-b-pins.md#rivet-guns-14-pins).

**The manual press in the note is now done by the punch solenoid**, `SOL_RVT_A_4` and `SOL_RVT_B_4`. avi may replace it with a stepper motor later.

**Where the parts are:** the solenoid rivet gun is on its Z plate. The rivet machine stands near the controllers, and the rivets go to the gun through a tube.

| On the gun, Z plate | In the rivet machine |
| --- | --- |
| Punch solenoid, solenoid 4 | Solenoids 1, 2 and 3 (Y2, Y3, Y4) |
| Fired sensor X0 | Load sensor X2 |
| – | Rivet VFD |

The rivet machine is one unit with its own VFD inside. avi removed its PLC, and Ctrl_B takes the PLC's place on the same terminals:

- **Outputs Y2 to Y5:** a relay contact closes each one to COM of the rivet machine. COM is not 0 V of our supplies.
- **Inputs X0 and X2:** they go to Ctrl_B through opto-isolators. The PLC may have supplied these inputs, so check the sensor supply and whether X2 is NPN or PNP.

## Signals

"To COM" in the note means the wire is shorted to COM, which switches that output on. "To OPEN" switches it off.

| Terminal | Part | Job | Gun A | Gun B |
| --- | --- | --- | --- | --- |
| Y2 | Solenoid 1 | Moves the rivet grab arm forward and grabs the rivet | PC2 | PC7 |
| Y3 | Solenoid 2 | Gets the rivet from the chamber | PC3 | PC8 |
| Y4 | Solenoid 3 | Opens the chamber | PC1 | PC6 |
| Y5 | Rivet VFD | The relay closes Y5 to COM. The note calls this "VFD off / short with common" | PC0 | PC5 |
| SIG | Solenoid 4, punch | Fires the rivet, in place of the manual press | PC4 | PC9 |
| X2 | Load sensor, RVT_2 | Rivet full, proximity sensor, NC | PB1 | PB10 |
| X0 | Fired sensor, RVT_1 | Rivet fired, magnetic switch with resistor, shorts to COM, NO | PB0 | PB2 |

## Order

| Step | Action | Y2 arm | Y3 get rivet | Y4 chamber | Punch |
| --- | --- | --- | --- | --- | --- |
| 1 | Y2 and Y4 on, wait 1 s | On | Off | On | Off |
| 2 | Y4 off, Y3 on, wait 2 s | On | On | Off | Off |
| 3 | Y3 off, Y2 off | Off | Off | Off | Off |
| 4 | Punch on, wait 0.5 s | Off | Off | Off | On |
| 5 | Punch off | Off | Off | Off | Off |

Steps 1 to 3 are from the note. Steps 4 and 5 are a proposal: the note says only "(Manual press) wait 0.5s", so the punch time must be tested.

```mermaid
flowchart TD
    S(["rivet_cycle event from the PC"]) --> A["Y2 on, Y4 on<br/>wait 1 s"]
    A --> B["Y4 off, Y3 on<br/>wait 2 s"]
    B --> C["Y3 off, Y2 off"]
    C --> L{"X2: rivet loaded?"}
    L -->|No| F["Stop and report a fault"]
    L -->|Yes| P["Punch on<br/>wait 0.5 s"]
    P --> X{"X0: rivet fired<br/>before the timeout?"}
    X -->|No| O["Punch off"] --> F
    X -->|Yes| D["Punch off, report done"]
```

The X2 and X0 checks and the fault path are proposals. The note lists the sensors but not where they are checked.

The note also says "All outputs must be synced to trigger". The docs read this as: the whole sequence starts from one event.

## Check before the first run

- **Test what closing Y5 to COM does.** The wiring is decided, but the note calls it "VFD off". If it stops the VFD, then a relay that is off, or a broken wire, lets the VFD run, and switching all outputs off does not stop it. The firmware must then use the opposite level. See question 32 in [open-questions.md](open-questions.md).
- **X0 as NO:** a broken wire reads as "not fired", so the cycle ends in a timeout fault. That is safe.
- **X2 as NC:** a broken wire reads as "rivet loaded", so it does not show a missing rivet.

## If the punch becomes a stepper motor

Each stepper needs PUL, DIR and ENA, so two guns need 6 signals, 2 drivers and a motor supply. Ctrl_A has only 1 free pin, so 6 do not fit there. Ctrl_B has 13 free pins. Nothing is reserved or decided yet.

## Cable lengths in the note

The note gives no unit. Millimetres is assumed.

| Run | Length | From the controller |
| --- | --- | --- |
| Controller to X motor, maximum | 5500 | 5.5 m |
| X motor to Y motor | 1000 | 6.5 m |
| Y motor to Z motor | 1800 | 8.3 m |

All are inside the 10 m used for the cable sizes in [wiring.md](wiring.md#cables-recommendations).
