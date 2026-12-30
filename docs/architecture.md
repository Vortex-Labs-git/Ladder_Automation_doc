# CNC Machine – High-Level Architecture

Master_Ctrl (PC) decides what happens and when. Ctrl_A (STM32F407VET6) runs all motion and Ctrl_B (NUCLEO-L073RZ) runs the tools; each executes events locally and reports back over USB serial. There is no wire between Ctrl_A and Ctrl_B, so all data between them passes through Master_Ctrl. ROS 2 runs only on Master_Ctrl, where one Python bridge script per controller handles its serial port and sets up its ROS node. This doc follows the Automated Ladder Machine design v1.3 drawing and the [parts list](parts.md); pin-level detail stays in the [Ctrl_A](ctrl-a-pins.md) and [Ctrl_B](ctrl-b-pins.md) pin maps.

The ROS interfaces, function names, serial protocol and database below are the proposed design. No firmware or PC software exists yet. Decisions already made are listed in [CLAUDE.md](../CLAUDE.md), and unanswered points in [open-questions.md](open-questions.md).

## Overview

**Machine structure**

| Unit | Travel | Carries | Motor, driver, supply |
| --- | --- | --- | --- |
| X axis (main) | about 2.5 m (see note) | The gantry | Motor_X NEMA34 12.5 Nm closed loop, M_Driver_X ZDM-2HA865, PSU_1 (70 V) |
| Y_A axis | 1 m, left side of gantry | Plate A | Motor_Y_A NEMA23 2.6–3 Nm, M_Driver_Y_A YKD2608MH-DK, PSU_2 (48 V) |
| Y_B axis | 1 m, right side of gantry | Plate B | Motor_Y_B NEMA23 2.6–3 Nm, M_Driver_Y_B YKD2608MH-DK, PSU_2 (48 V) |
| Plate A | – | Rivet gun A on Z_A_1, Spindle_A on Z_A_2 | NEMA34 3 Nm each; Z drivers YKD2608MH-DK, as on Y; PSU_3 |
| Plate B | – | Rivet gun B on Z_B_1, Spindle_B on Z_B_2 | NEMA34 3 Nm each; Z drivers YKD2608MH-DK, as on Y; PSU_4 |

**Layout:** X has one motor, on the left side, with two rails on the left and one on the right. On both plates the rivet gun is on the left and the spindle on the right. The rivet machines stand near the controllers and send rivets to the guns through tubes, see [rivet-process.md](rivet-process.md).

**X length:** the design was first described with about 2.5 m of X travel. A later description gives a 4 m axis: a 3 m bed with 0.5 m of free space at each end, so the gantry can leave the bed. The final travel is an [open question](open-questions.md).

The gantry is 1.5 m wide, so the Y_A and Y_B travel zones overlap by about 0.5 m in the middle; the L_Y1 impact limit switch trips if the plates touch. Each spindle has its own VFD (S_VFD_A HS320, S_VFD_B HS320) on one shared RS-485 bus, and its water pump (W_Pump_A, W_Pump_B) is powered from that VFD. Each rivet gun setup has a rivet VFD (R_VFD) run signal, solenoids and two sensors (RVT_1 click detection, RVT_2 rivet load full). The 180° table rotation motor will be added at the end, see [power.md](power.md).

**Design principles**

- **Event based.** The master sends an event ("home X", "move to X, Y_A, Y_B", "rivet"); the controller runs the whole process locally and returns progress and a result.
- **Star topology.** Ctrl_A, Ctrl_B and the Pendent each connect only to Master_Ctrl. A hold pressed on a secondary pendant travels Ctrl_B → Master_Ctrl → Ctrl_A.
- **ROS only on Master_Ctrl.** The STM32s and the ESP32 run plain firmware; Python bridge scripts turn ROS calls into serial frames and back.
- **Actions for long jobs, services for quick commands, topics for streaming state.** Homing, moves, spindle start and rivet cycles are ROS actions, so they report progress, return a result and can be cancelled.
- **One bundled status topic per controller.** Sensors are not published one topic each.
- **Safety is hardwired.** Limit switches and every e-stop button cut power through the Emergency Stop relay module, which cuts the AC side directly. The controllers only read separate status contacts and report them.

### Drive figures

| Axis | Mechanics | Starting settings (calculated, not yet tested) |
| --- | --- | --- |
| Y_A, Y_B | 2005 ball screw, 1000 mm, 5 mm per turn; belt 20T on the motor, 40T on the screw | 1,600 pulses/turn = 640 steps/mm; maximum about 2,000 mm/min; acceleration from 100 mm/s² |
| Z (spindle units) | T10 leadscrew, 8 mm lead; about 20 kg for plate and spindle | Start near 1,000 mm/min; the plate can slide down without power, see [safety.md](safety.md#z-axes-can-drop) |
| X | Not recorded yet | – |

## 1. Connectivity and protocols

Master_Ctrl connects to Ctrl_A, Ctrl_B and the Pendent over three separate USB serial links, and to nothing else in the machine. The controllers drive field devices through buffers, opto-isolators and a relay module; only the spindle VFDs use a bus (RS-485). A separate "Connectivity and protocols" doc with detailed drawings is planned but not written.

```mermaid
flowchart TB
    PEND["<b>Pendent</b> (ESP32 WROOM)<br/>TFT, hand wheel, keys"]
    PC["<b>Master_Ctrl</b> (PC)<br/>ROS 2, bridges, DB, UI"]
    A["<b>Ctrl_A</b> (STM32F407VET6)<br/>motion"]
    B["<b>Ctrl_B</b> (NUCLEO-L073RZ)<br/>tools and panels"]
    SEC["Secondary pendants x2<br/>start, hold, e-stop"]
    DRV["7 stepper drivers<br/>X, Y_A, Y_B, Z_A_1, Z_A_2, Z_B_1, Z_B_2"]
    PROX["15 proximity sensors"]
    LIM["15 limit switches"]
    RIV["Rivet guns x2<br/>R_VFD run, solenoids, RVT_1, RVT_2"]
    SPN["Spindle VFDs x2<br/>spindles and water pumps"]
    IND["Lights and buzzer"]
    ES["<b>Emergency Stop relay</b><br/>hardwired, cuts the AC side"]

    PEND <-->|USB serial| PC
    PC <-->|USB serial| A
    PC <-->|USB serial| B
    A -->|ENA, DIR, PUL through 74ACT245 buffers| DRV
    PROX -->|24 V, opto-isolated| A
    LIM -->|status contact| A
    B <-->|relay module, opto-isolated inputs| RIV
    B <-->|RS-485| SPN
    B -->|relay module| IND
    SEC -->|24 V, opto-isolated| B
    LIM ==>|safety contacts| ES
    SEC ==>|e-stop| ES
    PEND ==>|e-stop| ES
```

Thick arrows are the hardwired safety circuit, which does not pass through any controller.

Ctrl_A and Ctrl_B never talk directly. The Emergency Stop relay module sits outside the controllers and cuts AC power on its own.

| Link | Protocol / signal | Carries |
| --- | --- | --- |
| Master_Ctrl ↔ Ctrl_A | USB serial through a USB-serial adapter (USART1); ctrl_a_bridge.py on the PC | Axis events; axis, sensor and limit state |
| Master_Ctrl ↔ Ctrl_B | USB serial through the Nucleo’s ST-LINK port (USART2, 115200 baud 8N1); ctrl_b_bridge.py on the PC | Spindle, rivet and indicator events; tool and secondary pendant state |
| Master_Ctrl ↔ Pendent (ESP32 WROOM) | USB serial; pendant_bridge.py on the PC | Operator inputs; data for its 3.5" TFT display |
| Ctrl_A ↔ Ctrl_B | None | Everything between them goes through Master_Ctrl |
| Master_Ctrl ↔ monitor, mouse, keyboard | HDMI and USB | Operator UI |
| Ctrl_A → 7 stepper drivers | ENA, DIR, PUL at 5 V through 74ACT245 buffers | Motion commands; one hardware timer per PUL |
| Motor_X → M_Driver_X | Encoder | Closed loop inside the driver only |
| 15 proximity sensors → Ctrl_A | 24 V through opto-isolators | X and Y home/end, Z upper (home) and lower (max travel) sensors; all NC except the four Z upper sensors, which are NO |
| 15 limit switches → Ctrl_A | 24 V NO contact through opto-isolators | Which switch was hit (the NC contacts go to the safety relay) |
| Ctrl_B ↔ S_VFD_A, S_VFD_B | RS-485 Modbus, one shared bus, addresses 1 and 2 | Spindle run/stop, speed, read-back and fault codes |
| S_VFD_A/B → Spindle_A/B, W_Pump_A/B | Power | Spindle 3-phase power; pump power |
| Ctrl_B → rivet gun setups A, B | Relay module | R_VFD run signal and solenoids per gun |
| RVT_1 (NO), RVT_2 (NC) per gun → Ctrl_B | 24 V through opto-isolators | Gun click detected; rivet load full |
| Ctrl_B → lights and buzzer | Relay module | Red, yellow, green lights, buzzer, indicators 4 and 5 (provisional) |
| 2 secondary control pendants → Ctrl_B | 24 V through opto-isolators | Start, hold, e-stop status |
| E-stop buttons, limit switches → Emergency Stop relay module | Hardwired | Cuts the AC side directly; no software involved |

**Bus and protocol choices**

- **ROS only on Master_Ctrl.** Each bridge script owns one serial port and exposes that controller’s topics, services and actions, so the rest of the PC sees a normal ROS 2 node.
- **USB serial** is the simplest transport for controllers inside Controller Box 1, next to the PC. If noise from the VFDs becomes a problem, move a link to RS-485; only the bridge script’s port settings change.
- **RS-485 Modbus** for the spindle VFDs uses three Ctrl_B pins for both VFDs and gives read-back of real speed and fault codes.

**Serial bridge protocol (proposed)**

- **Framing:** each frame carries a start byte, message ID, sequence number, length, payload and CRC16, so the bridge can drop corrupt frames.
- **Commands:** the bridge turns an action goal or service call into a command frame; the controller answers with an ack (or a nack with a reason), then progress and done frames that become action feedback and results.
- **State:** each controller sends state frames at a fixed rate and event frames on change; the bridge publishes them as the topics in section 2.
- **Heartbeat:** the bridge sends an alive frame every 50 ms. If none arrives for 200 ms, Ctrl_A slows the motors to a stop and Ctrl_B switches its outputs off. The bridge raises a fault if a controller goes silent.
- **Priority:** a hold frame from Ctrl_B jumps the queue on Ctrl_B, in the master, and on the way to Ctrl_A.

## 2. ROS interface per MCU

Each controller’s Python bridge on the PC exposes a small set of actions (long jobs), services (quick commands) and topics (state) under that controller’s namespace, and maps each one to serial frames. Message and action types live in one ROS package, cnc_msgs, used only on the PC; the firmware only sees serial frames.

### Ctrl_A – motion (all 7 axes and their sensors)

| Interface | Type | Direction | Process on the controller |
| --- | --- | --- | --- |
| /ctrl_a/home | Action (Home) | Master → Ctrl_A | Homes one axis or ALL in a safe order (Z first); feedback = phase, result = homed or fault |
| /ctrl_a/move_xy | Action (MoveXY) | Master → Ctrl_A | Moves X, Y_A, Y_B to a target at a given feed; feedback = live position, result = reached or aborted |
| /ctrl_a/move_z | Action (MoveZ) | Master → Ctrl_A | Moves one Z unit down to a target or up to its upper sensor; result = reached or aborted |
| /ctrl_a/jog_cmd | Topic (JogCmd) | Master → Ctrl_A | Continuous or step jog of one axis; stops if messages stop arriving |
| /ctrl_a/hold | Service | Master → Ctrl_A | Decelerates and holds position; a second call with resume=true continues |
| /ctrl_a/stop | Service | Master → Ctrl_A | Decelerates every axis to a stop and cancels running actions |
| /ctrl_a/safety_stop | Service | Master → Ctrl_A | After an e-stop: stop all pulses at once and mark every axis not homed |
| /ctrl_a/enable | Service | Master → Ctrl_A | Enables or releases drivers; refuses to release a Z axis, because its head can drop |
| /ctrl_a/reset_fault | Service | Master → Ctrl_A | Clears a latched fault after the operator acknowledges it |
| /ctrl_a/set_params | Service | Master → Ctrl_A | Loads steps/mm, speeds, accelerations, soft limits and the Y_A/Y_B minimum gap |
| /ctrl_a/axis_state | Topic (AxisState), about 20–50 Hz | Ctrl_A → Master | Position, homed, moving and enabled flags for all 7 axes |
| /ctrl_a/io_state | Topic (IoState), on change + about 5 Hz | Ctrl_A → Master | All 15 proximity sensors and 15 limit switches in one message |
| /ctrl_a/event | Topic (MachineEvent), on change | Ctrl_A → Master | Limit hit (switch name + axis position), homing failed, Z sensor fault, collision guard, heartbeat lost |

### Ctrl_B – tools, indicators and secondary pendants

| Interface | Type | Direction | Process on the controller |
| --- | --- | --- | --- |
| /ctrl_b/spindle_run | Action (SpindleRun) | Master → Ctrl_B | Sends run and speed to that plate’s S_VFD over RS-485, waits until actual speed reaches set; result = at speed or fault |
| /ctrl_b/spindle_stop | Service | Master → Ctrl_B | Stops that plate’s VFD over RS-485 |
| /ctrl_b/rivet_cycle | Action (RivetCycle) | Master → Ctrl_B | Loads a rivet, checks the load, fires the punch solenoid, waits for the RVT_1 click or a timeout |
| /ctrl_b/indicator_set | Service | Master → Ctrl_B | Sets each light (red, yellow, green, indicators 4 and 5) and the buzzer to off, on or blink |
| /ctrl_b/outputs_off | Service | Master → Ctrl_B | Stops both spindles and switches every solenoid and R_VFD relay off |
| /ctrl_b/reset_fault | Service | Master → Ctrl_B | Clears a latched VFD or rivet fault |
| /ctrl_b/tool_state | Topic (ToolState), about 5–10 Hz | Ctrl_B → Master | Per plate: spindle run, rpm set and actual, VFD fault code; R_VFD and solenoid outputs; RVT_1, RVT_2 |
| /ctrl_b/panel_io | Topic (PanelIo), on change | Ctrl_B → Master | Both secondary pendants: start, hold, e-stop status; safety relay status (proposed); hold is sent first |
| /ctrl_b/event | Topic (MachineEvent), on change | Ctrl_B → Master | VFD fault, rivet timeout, rivet load low, heartbeat lost |

### Pendent

| Interface | Type | Direction | Process |
| --- | --- | --- | --- |
| /pendant/cmd | Topic (PendantCmd), on change | Pendent → Master | Menu selection, arrow keys, axis selector, speed selector, hand wheel counts |
| /pendant/display | Topic (PendantDisplay), about 5 Hz | Master → Pendent | Menu page, mode, positions, job progress, active alarm text for the 3.5" TFT |

### Shared

| Interface | Type | Direction | Process |
| --- | --- | --- | --- |
| Heartbeat | Serial alive frame every 50 ms | Each bridge → its controller | A controller that hears nothing for 200 ms stops on its own |
| /master/machine_state | Topic, on change | Master → UI, Pendent bridge | Machine mode (not homed, idle, manual, auto, hold, fault, e-stop) and job status |

## 3. MCU function list

Each event from the master maps to one firmware function that runs to completion on the controller, with the safety checks done locally before and during the run. Names below are the planned firmware function names; detail comes in the firmware design.

**Coordinate frame (proposed):** X = 0 at P_X1 (gantry at bed start), positive along the 2.5 m travel. Y_A = 0 at P_YA1 (left home) and Y_B = 0 at P_YB1 (right home), both positive toward the centre, so the plate gap is 1500 mm − (Y_A + Y_B + plate widths). Z = 0 where the upper sensor triggers, positive downward.

**Z units and their sensors.** On each plate, motor 1 and sensors 1 and 2 belong to the rivet gun. Motor 2 and sensors 3 and 4 belong to the spindle.

| Z unit | Motor | Upper sensor (home), NO | Lower sensor (deepest point), NC | Limit switches |
| --- | --- | --- | --- | --- |
| Rivet A | Z_A_1 | P_ZA1 | P_ZA2 | L_ZA1, L_ZA2 |
| Spindle A | Z_A_2 | P_ZA3 | P_ZA4 | L_ZA3, L_ZA4 |
| Rivet B | Z_B_1 | P_ZB1 | P_ZB2 | L_ZB1, L_ZB2 |
| Spindle B | Z_B_2 | P_ZB3 | P_ZB4 | L_ZB3, L_ZB4 |

**Z homing and travel.** The upper sensor sits just below the top position and the lower sensor at the deepest allowed point; both are adjustable.

1. At start, read each Z unit’s upper sensor. If it is not triggered, move that plate up until it triggers. The plate is then out of the critical zone.
2. X and Y may move only when all four upper sensors are triggered.
3. To drill or rivet, stop X and Y, move the plate down to its target, then back up until the upper sensor triggers.
4. If the lower sensor triggers on the way down, stop at once.

```mermaid
flowchart TD
    S([Start]) --> R{"Upper sensor<br/>triggered?"}
    R -->|No| U["Move plate up slowly"]
    U --> C{"Triggers before the<br/>top limit switch?"}
    C -->|No| F["Limit switch causes<br/>an emergency stop"]
    C -->|Yes| K["Plate is out of the critical zone"]
    R -->|Yes| K
    K --> A4{"All four Z units up?"}
    A4 -->|No| W["X and Y stay locked"]
    A4 -->|Yes| XY["X and Y may move"]
```

The Z checks that are still proposals, such as testing that the upper sensor releases, are in [ctrl-a-pins.md](ctrl-a-pins.md#proposed-safety-checks).

### Ctrl_A functions

| Function | Triggered by | Process |
| --- | --- | --- |
| home_all() | /ctrl_a/home, axis=ALL | All four Z units up to their upper sensors, then Y_A and Y_B to P_YA1 and P_YB1, then X to P_X1. This order avoids crashes |
| home_axis(axis) | /ctrl_a/home, one axis | Fast seek to the home sensor, back off, slow re-approach, set zero. Fault if a limit switch trips first |
| home_z(unit) | home_all(), /ctrl_a/home | Moves up slowly until the upper sensor triggers; if it never triggers, the top limit switch causes an emergency stop |
| move_xy(x, y_a, y_b, feed) | /ctrl_a/move_xy | Check homed, soft limits, Y gap and Z interlock; plan one profile so X, Y_A and Y_B arrive together; run; report position |
| move_z(unit, target) | /ctrl_a/move_z | Check X and Y stopped; move down to target (stop at the lower sensor) or up until the upper sensor triggers |
| jog(axis, dir, speed or step) | /ctrl_a/jog_cmd | Same checks as a move; stops if no jog message arrives for about 200 ms |
| hold(resume) | /ctrl_a/hold | Decelerates all axes and keeps position; resume continues the interrupted action |
| stop_all() | /ctrl_a/stop, faults, lost heartbeat | Controlled deceleration of every axis, cancels running actions |
| safety_stop() | /ctrl_a/safety_stop | Stops all pulses at once and clears every homed flag, so homing is required |
| enable_drivers(mask) | /ctrl_a/enable | Sets each driver’s ENA line; never releases a Z axis |
| motion_planner() | Internal | Builds acceleration and deceleration profiles from feed and limits |
| step_generator() | Internal, one hardware timer per PUL | Each motor runs at its own speed at the same time |
| proximity_isr() | Internal, input interrupts | Latches home, end and Z sensor edges for homing and Z moves |
| limit_scan() | Internal, timer every 0.1 ms | Any limit switch NO contact closes: stop all pulses, latch the first switch, report it with the axis position |
| collision_guard() | Internal, every cycle | Keeps the Y_A to Y_B gap above min_gap during moves and jogs; L_Y1 is the hardware backup |
| z_lock(motor, locked) | Internal, power cut, lost heartbeat | Switches the lock solenoid of one Z plate. Unlocks only after the driver is on, locks after the motor stops |
| z_interlock() | Internal | Allows XY motion only when all four upper sensors are triggered and step counts agree |
| z_sensor_check() | Internal | The upper sensor must release when its plate goes down; if not, stop and report a sensor fault |
| publish_state() | Internal, periodic | Sends axis and I/O state frames |
| heartbeat_watchdog() | Internal | No alive frame for 200 ms: stop_all(), report heartbeat lost |

### Ctrl_B functions

| Function | Triggered by | Process |
| --- | --- | --- |
| spindle_run(plate, rpm) | /ctrl_b/spindle_run | Writes run and speed to S_VFD_A or S_VFD_B over Modbus; waits until actual speed reaches set |
| spindle_stop(plate) | /ctrl_b/spindle_stop, faults | Writes stop to that VFD and waits for spin-down |
| vfd_poll() | Internal, periodic | Reads actual speed, current and fault code from both VFDs on the shared bus |
| rivet_cycle(plate) | /ctrl_b/rivet_cycle | Runs the sequence in [rivet-process.md](rivet-process.md): load the rivet, check RVT_2, fire the punch, wait for the RVT_1 click with a timeout |
| indicator_set(pattern) | /ctrl_b/indicator_set | Drives the lights and buzzer through the relay module |
| outputs_off() | /ctrl_b/outputs_off, power cut, lost heartbeat | Stops both spindles, switches all solenoids and R_VFD relays off |
| read_panel_inputs() | Internal, 1 ms timer and interrupts | Reads start, hold and e-stop status from both secondary pendants; sends hold before any other frame |
| relay_status_guard() | Internal, proposed input | Safety relay cut power: outputs_off() and report it, so nothing restarts by itself |
| publish_state() | Internal, periodic | Sends tool state and panel I/O frames |
| heartbeat_watchdog() | Internal | No alive frame for 200 ms: outputs_off(), red light on |

## 4. Pendants

The machine has one main Pendent for setup and manual work, and two secondary control pendants for running jobs. Pendants only send requests and show status; the master checks the machine mode before turning a request into a controller event. Every e-stop button is wired into the Emergency Stop relay module, not sent over serial.

### Main Pendent

**Hardware and link:** an ESP32 WROOM with a 3.5" TFT display, connected to Master_Ctrl over USB serial and handled by pendant_bridge.py. If its link is lost while jogging, the master stops the jog.

**Basic options**

| Control | What the operator does | What the master does |
| --- | --- | --- |
| Menu selection | Pick a page or command (mode, home, spindle, fault reset) | Runs the chosen command if the mode allows it |
| Arrow keys | Move through menus and confirm | Updates the menu page on the display |
| Axis selector | Pick X, Y_A, Y_B, Z_A_1, Z_A_2, Z_B_1 or Z_B_2 | Sets the target for jog and home |
| Speed selector | Pick the jog speed or step size | Sets the jog step for the hand wheel |
| Hand wheel | Turn to jog the selected axis | Streams /ctrl_a/jog_cmd (Manual mode only) |
| E-stop | Press the button | Hardwired to the relay module; nothing over serial |

**Display:** menu page, machine mode, positions of all axes, spindle speed per plate, job progress and the active alarm text.

### Secondary control pendants (2)

Each has a start button, a hold button and an e-stop button, wired to Ctrl_B.

| Button | Path | Result |
| --- | --- | --- |
| Start | Ctrl_B → Master_Ctrl | Sequencer starts or resumes the loaded job in Auto mode; Ctrl_B never switches an output itself |
| Hold | Ctrl_B → Master_Ctrl → Ctrl_A, sent ahead of every other frame | Sequencer pauses and calls /ctrl_a/hold; works only while the PC and its bridge scripts run |
| E-stop | Hardwired to the relay module; a separate contact tells Ctrl_B which button was pressed | AC power is cut; the master calls /ctrl_a/safety_stop and /ctrl_b/outputs_off, and homing is required after reset |

Use the e-stop, not hold, when someone is in danger.

## 5. Master_Ctrl internals

The sequencer node is the only place that makes event decisions: it reads machine state, decides the next step and sends it to an MCU as an action. Every other node either moves data in (MCU, Pendent), stores it (DB) or shows it (UI).

```mermaid
flowchart TB
    MCU["Ctrl_A, Ctrl_B"]
    PEN["Pendent"]
    BR["ctrl_a_bridge<br/>ctrl_b_bridge"]
    PB["pendant_bridge"]
    AGG["state_aggregator"]
    SEQ["<b>sequencer</b><br/>event decisions"]
    JOB["job_manager"]
    LOG["db_logger"]
    DB[("Local DB<br/>SQLite")]
    UI["ui_backend"]
    MON["Monitor, mouse, keyboard"]

    MCU <-->|serial| BR
    PEN <-->|serial| PB
    BR -->|state, events| AGG
    AGG -->|machine_state| SEQ
    SEQ -->|actions, services| BR
    PB -->|requests| SEQ
    JOB -->|job steps| SEQ
    UI -->|commands| SEQ
    AGG -->|log| LOG
    LOG -->|write| DB
    AGG -->|live state| UI
    DB -->|history| UI
    UI <-->|HDMI, USB| MON
```

State flows into the DB and UI; commands from the Pendent, the UI and jobs all pass through the sequencer before reaching an MCU.

### Nodes

| Node | Role |
| --- | --- |
| ctrl_a_bridge, ctrl_b_bridge, pendant_bridge (Python scripts) | One per controller: owns its serial port, turns action goals and service calls into command frames, and turns state frames into topics, feedback and results |
| state_aggregator | “Real time data processing” in the drawing: merges axis, I/O, tool and panel state into /master/machine_state; tracks heartbeats |
| sequencer | “Main Process / event executor” in the drawing: state machine that runs homing, manual commands, jobs, hold and e-stop handling; the only node that sends commands to Ctrl_A or Ctrl_B |
| job_manager | Loads a job (list of drill and rivet points per plate), validates it against travel and Y gap, hands steps to the sequencer |
| db_logger | Writes sensor, driver and user data and logs to the local DB |
| ui_backend | Serves the operator UI on the HDMI monitor, takes mouse and keyboard input and forwards commands to the sequencer |

### Sequencer states and decisions

- **States:** BOOT → NOT_HOMED → HOMING → IDLE → MANUAL or AUTO_RUNNING → HOLD, with FAULT and E_STOP reachable from any state. Both return to NOT_HOMED after reset.
- **Drill step:** move_xy to the point → spindle_run → move_z (spindle) down to depth → move_z up to the upper sensor → next point. The spindle stays on between points of the same job.
- **Rivet step:** move_xy to the point → move_z (rivet) down → rivet_cycle → move_z up to the upper sensor.
- **Parallel plates (proposal):** X is shared, so the job_manager pairs A and B points that share an X position and runs both plates in the same stop.
- **Hold:** a hold from either secondary pendant pauses the sequencer and calls /ctrl_a/hold; start resumes.
- **E-stop:** e-stop status from Ctrl_B → /ctrl_a/safety_stop and /ctrl_b/outputs_off → E_STOP; homing is required after reset.
- **Faults:** any /ctrl_a/event or /ctrl_b/event fault → cancel actions, stop spindles, red light and buzzer, log it, wait for operator reset.
- **Indicators:** the sequencer sets the lights from the machine state through /ctrl_b/indicator_set.

### Local DB (SQLite, proposed)

| Data | Written by | Holds |
| --- | --- | --- |
| Jobs and job steps | job_manager, sequencer | Job file, points, plate, tool, start, end and result of each step |
| Sensor data | db_logger | Proximity, limit, rivet sensor and pendant input changes, with time |
| Driver data | db_logger | Downsampled axis positions and spindle speeds, about 1 Hz |
| User data | ui_backend | Operators, machine parameters (steps/mm, speeds, soft limits, min_gap) pushed to Ctrl_A at boot |
| Logs | db_logger | Every fault, hold, e-stop and notable event with time and source controller |

### UI data flow

- **Live view:** ui_backend subscribes to /master/machine_state and the event topics and shows positions, spindle speed, sensor lamps and alarms on the HDMI monitor.
- **Commands:** UI buttons (home, start, hold, stop, load job) go to the sequencer, never straight to a controller.
- **History:** job history, alarm log and parameter pages read from the local DB.

## Open items

See [open-questions.md](open-questions.md).
