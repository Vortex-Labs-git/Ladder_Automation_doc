# CNC drilling and riveting machine

Design documentation for the Automated Ladder Machine, a gantry CNC that drills and rivets aluminium. Two heads work side by side, each with a spindle and a rivet gun.

**Status:** design v1.3. Pins are assigned, but wiring has not started and there is no firmware yet. Several parts are still to be chosen, see [open questions](docs/open-questions.md).

## How it works

- The **X axis** moves the gantry along the bed.
- The gantry carries two independent **Y axes**, Y_A on the left and Y_B on the right, each with a tool plate.
- Each plate has two **Z units**: motor 1 moves the rivet gun and motor 2 moves the spindle.
- At each stop, X moves first, then both Y axes move together. The spindles drill, the rivet guns rivet, and the machine goes to the next stop.

```mermaid
flowchart TB
    PEN["Pendent<br/>ESP32 WROOM"] <-->|USB serial| PC["Master_Ctrl<br/>PC with ROS 2"]
    PC <-->|USB serial| A["Ctrl_A<br/>STM32F407VET6"]
    PC <-->|USB serial| B["Ctrl_B<br/>NUCLEO-L073RZ"]
    A --> M["7 stepper drivers<br/>15 proximity sensors<br/>15 limit switches"]
    B --> T["2 rivet guns, 2 spindle VFDs<br/>lights, buzzer<br/>2 secondary pendants"]
```

## 3D view

[![3D model of the machine](docs/3d/ladder_machine_3d.jpg)](docs/3d/ladder_machine_3d.html)

[docs/3d/ladder_machine_3d.html](docs/3d/ladder_machine_3d.html) is an animation of homing, drilling and riveting. GitHub shows only its code, so download the file and open it in a browser. It needs internet to load the 3D library.

The layout and the event order follow the design. Part shapes, tool spacing, the ladder and the hole positions are assumptions, so do not take sizes from it.

## Boards

| Name | Hardware | Job |
| --- | --- | --- |
| Master_Ctrl | PC with ROS 2 | Runs the job, the UI and the database, and sends events to the other boards |
| Ctrl_A | STM32F407VET6 | Moves all 7 motors and reads the motion sensors and limit switches |
| Ctrl_B | NUCLEO-L073RZ | Runs the rivet guns, spindles, lights, buzzer and secondary pendants |
| Pendent | ESP32 WROOM | Main hand control with a 3.5" TFT display |
| Emergency Stop relay | Not chosen | Cuts AC power by hardwired contacts, with no software involved |

Ctrl_A and Ctrl_B are not connected to each other. All data goes through Master_Ctrl.

## Documents

| Document | What it covers |
| --- | --- |
| [Architecture](docs/architecture.md) | System design, links, ROS interfaces, functions and Z homing |
| [Ctrl_A pins](docs/ctrl-a-pins.md) | STM32F407VET6 pin map, wiring rules and CubeIDE settings |
| [Ctrl_B pins](docs/ctrl-b-pins.md) | NUCLEO-L073RZ pin map, wiring rules and CubeIDE settings |
| [Parts list](docs/parts.md) | Every part, its tag and what is still to choose |
| [Rivet gun process](docs/rivet-process.md) | Steps, timing and signals of one rivet cycle |
| [Wiring](docs/wiring.md) | Every wire tag, pin and pin type, by axis |
| [Sheet copies](docs/sheets/README.md) | CSV copies of the parts and wiring Google Sheet |
| [Power](docs/power.md) | Proposed distribution board, breakers and power supplies |
| [Safety](docs/safety.md) | Emergency stop, limit switches, Z axes and rules before power-on |
| [Open questions](docs/open-questions.md) | What still needs an answer |
| [CLAUDE.md](CLAUDE.md) | Context and decisions, read automatically by Claude Code |

**Source files:** [design drawing v1.3](CNC_High_level_design.v1.3.png) and avi's parts and wiring Google Sheet, copied in [docs/sheets](docs/sheets/README.md).

> [!WARNING]
> This machine uses mains voltage and has moving heads that can fall. Read [Safety](docs/safety.md) before wiring or powering anything.
