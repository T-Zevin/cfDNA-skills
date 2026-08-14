# Protocol Profile template: UMI-aware targeted cfDNA panel

This profile is a lockable template, not a claim that one universal wet-lab protocol is equivalent across panels. Before running the route, replace every bracketed item with the actual validated kit manual, protocol revision, and permitted deviation.

| Stage | Record and lock |
|---|---|
| Collection | Tube type, blood volume, collection-to-first-spin time, centrifugation, plasma aliquot, storage and freeze-thaw count |
| Extraction | Kit/manufacturer, input plasma volume, elution volume, cfDNA yield, fragment profile, and extraction-control result |
| Library | Kit and revision, input mass, UMI sequence/source/length, duplex status, PCR cycles, indexes, cleanup and library QC |
| Capture/panel | Panel ID, BED version, bait/probe revision, hybridization/capture conditions, target territory, and reportable regions |
| Sequencing | Instrument, flow cell, read layout, index reads, lane allocation, demultiplexing revision, target raw reads and unique molecules |
| Controls | No-template/extraction controls, known-variant positive control, matched WBC policy, PoN version, and re-run criteria |

Record an actual protocol as reported, verified equivalent, operational alternative, or unvalidated adaptation. Do not assume an UMI parser from a different kit understands this library's read structure.
