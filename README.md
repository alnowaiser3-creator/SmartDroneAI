# SmartDroneAI

> **Project status:** Prototype concept. This README describes planned monitoring capabilities. Items marked **[TODO]** or **[VERIFY]** need confirmation against the source code and hardware. It does not claim that live video, 4G connectivity, or flight telemetry is currently working.

## Overview

SmartDroneAI explores how a DJI Phantom 2 Vision+ could send live video and flight information to a centralized operations room over a 4G connection.

The intended monitoring view would include the aircraft's GPS position, battery level, altitude, speed, and flight status. These are project goals. The camera and flight-data interfaces, network path, and receiving dashboard still need to be verified against the code and aircraft.

## Goals

- Investigate a safe, read-only path for receiving video and flight data from the Phantom 2 Vision+.
- Explore sending that information over a cellular connection to an operations-room service.
- Present available video and telemetry together, with timestamps and clear indicators when data is missing or stale.
- Keep the aircraft's original flight controls and safety behavior independent from the monitoring link.

## Current status

| Capability | Status |
|---|---|
| Project target: DJI Phantom 2 Vision+ | Target platform; physical integration not verified |
| Live video to the operations room | Proposed; camera access and end-to-end streaming are unverified |
| GPS, battery, altitude, speed, and flight status | Proposed; data source and interface are unverified |
| 4G data link | Proposed; modem, carrier compatibility, and connection are unverified |
| Operations-room receiver or dashboard | **[VERIFY]** Confirm whether implemented |
| AI or dispatch functions | **[VERIFY]** Confirm actual modules and distinguish simulation from live aircraft integration |

## Proposed architecture

The following is a design target, not a verified implementation:

```text
DJI Phantom 2 Vision+
  ├─ camera video ───────────────┐
  └─ available flight data ──────┤
                                 v
                    Onboard interface / computer
                                 |
                         4G modem + SIM
                                 |
                    Internet transport [TODO]
                                 |
               Operations-room receiver / dashboard
```

Document the actual source of video and telemetry, onboard interface, transport protocol, backend, and dashboard after verifying the code and hardware. Do not assume that connecting a computer or modem to the aircraft exposes its camera feed or flight-controller data.

## Hardware

The following components are candidates from project planning, not a confirmed bill of materials:

| Component | Role | Status |
|---|---|---|
| DJI Phantom 2 Vision+ | Target aircraft and camera system | Target platform; connection method **[VERIFY]** |
| Companion computer, such as Raspberry Pi Zero 2 W | Proposed onboard processing | Candidate only; fit, interface, power draw, and installation **[VERIFY]** |
| 4G LTE modem, such as SIMCom A7670E | Proposed cellular uplink | Candidate only; exact board, supported bands, carrier, antenna, and driver **[VERIFY]** |
| SIM and data plan | Cellular service | **[TODO: document provider and requirements]** |
| Regulated power supply and wiring | Power for added electronics | **[TODO: document tested input/output ratings and protection]** |
| microSD card and mounting/enclosure | Storage and physical installation | **[VERIFY: list actual parts, capacity, and mounting method]** |
| Operations-room computer or server | Receives and displays data | **[TODO: document actual target environment]** |

Confirm the aircraft's available interfaces and power limits before purchasing or installing components. The proposed parts have not been verified as a compatible or flight-tested assembly.

## Software

Fill in these details from the source tree:

- **Language and runtime:** [VERIFY]
- **Onboard application and entry point:** [VERIFY]
- **Video capture, encoding, and transport components:** [VERIFY]
- **Telemetry input and field mapping:** [VERIFY]
- **Receiver, API, or dashboard:** [VERIFY]
- **Configuration files and required environment variables:** [VERIFY]
- **Dependency manifest and supported versions:** [VERIFY]
- **Simulation or AI modules, if present:** [VERIFY; state whether they use simulated or live data]

Do not present a simulation as proof of live aircraft integration. Identify which data is generated, replayed, or read from the aircraft.

## Setup

Add setup instructions verified against the repository:

1. **Get the code:** [TODO: repository URL and checkout/download instructions]
2. **Install prerequisites:** [TODO: operating system, runtime version, system packages, and hardware drivers]
3. **Install project dependencies:** [TODO: use the command and manifest that exist in this repository]
4. **Configure the application:** [TODO: configuration file or environment variables; never commit credentials]
5. **Prepare the hardware:** [TODO: verified wiring, power, modem, and aircraft interface steps]

## Run

**Onboard component:** [TODO: exact command from the repository]

**Operations-room receiver or dashboard:** [TODO: exact command from the repository]

**Simulation or local development mode:** [TODO: exact command, if implemented]

Confirm each command from the actual entry points. Document any required services, ports, credentials, and configuration. Do not connect unverified hardware to flight-control circuits as part of a software startup procedure.

## Data and connection behavior

Document the actual message format once it is implemented and verified:

| Field | Expected meaning | Source / unit |
|---|---|---|
| Timestamp | Time the sample was produced | [TODO] |
| GPS position | Latitude and longitude | [TODO: aircraft interface or other source] |
| Battery | Remaining charge or voltage | [TODO: exact value and unit] |
| Altitude | Height relative to a documented reference | [TODO: source and unit] |
| Speed | Speed with a documented reference/frame | [TODO: source and unit] |
| Flight status | State reported by the aircraft or software | [TODO: define states] |
| Video | Live camera stream | [TODO: source, encoding, and transport] |

The receiver should show when a value is unavailable or stale instead of presenting an old sample as current. Record timestamps and units consistently.

## Current limitations

- Access to the Phantom 2 Vision+'s camera feed and flight data has not been verified.
- Live video capture, encoding, 4G transmission, and operations-room playback are unconfirmed.
- GPS, battery, altitude, speed, and flight-status extraction are unconfirmed.
- Hardware fit, weight, electrical load, cellular coverage, latency, and connection recovery have not been flight-tested.
- No remote flight-control capability is described or implied by this monitoring prototype.

Update this section as each capability is demonstrated, and include the test setup and result rather than marking it complete based on design intent alone.

## Safety and security

- Keep the aircraft's original controller and onboard safety behavior in charge of flight. Do not rely on a cellular or internet connection for safe control or recovery.
- Treat this project as monitoring-only unless a separate control system is designed, reviewed, and tested.
- Remove propellers during bench wiring and electronics tests. Secure added hardware and verify power, current draw, temperature, electromagnetic interference, balance, and clearance before any flight test.
- Test incrementally: bench tests first, then controlled ground checks, followed by a suitable test area and conditions. Stop if the aircraft or original control link behaves unexpectedly.
- Follow applicable local aviation rules and operate with the required permissions and supervision.
- Protect the operations-room service with authenticated, encrypted connections. Keep SIM credentials, API keys, and server secrets out of source control.

## Roadmap

1. **Inspect the repository:** document the actual tree, dependencies, entry points, and what currently runs.
2. **Verify the ground software independently:** run any existing simulator or receiver with clearly labeled test data.
3. **Prove the cellular path on the bench:** send a harmless test message through the selected modem and receiver.
4. **Identify aircraft data interfaces:** establish which video and telemetry fields are available without changing flight-control behavior.
5. **Add read-only video and telemetry ingestion:** document formats, units, timestamps, and stale-data handling.
6. **Test the complete monitoring path on the ground:** measure reliability and latency before any controlled flight evaluation.
7. **Document demonstrated results:** update the status table, setup steps, limitations, and hardware list with evidence from each test.

## Contributing

Contributions should include the hardware and software setup used, the exact test data source (simulated or live), and any safety impact. Keep credentials and personal or operational flight data out of commits.

## License

[TODO: Add the project's chosen license. Until a license is added, reuse and redistribution terms are not specified.]
