# Protocol Profile 01: plasma cfDNA paired-end WGS

**Profile ID:** `screening-fragmentomics-wgs/lab-01`

**Anchor study:** Cristiano et al., *Nature* (2019), DOI [10.1038/s41586-019-1272-6](https://doi.org/10.1038/s41586-019-1272-6)

**Primary extraction manual:** [QIAamp Circulating Nucleic Acid Kit](https://www.qiagen.com/us/products/discovery-and-translational-research/dna-rna-purification/dna-purification/cell-free-dna/qiaamp-circulating-nucleic-acid-kit)

This profile fixes the specimen-to-sequencing chain used by the Route Pack. Record the exact product, manual revision, lot, operator, time, temperature, input, elution, and deviation in the run manifest.

## Historical replay profile

The anchor study reported:

1. EDTA whole blood processed immediately or stored at 4 °C and processed within one day. A Streck-tube branch was used for three serially monitored patients and processed within two days.
2. First separation at 800 × g for 10 minutes at 4 °C, followed by transfer and a second spin at 18,000 × g at room temperature.
3. Plasma storage at −80 °C.
4. cfDNA extraction with the QIAamp Circulating Nucleic Acid Kit into LoBind tubes and fragment assessment on an Agilent 2100 Bioanalyzer.
5. Five to 250 ng cfDNA input into a modified NEBNext DNA Library Prep workflow for Illumina. The study reports an on-bead AMPure XP workflow, adjusted reagent volumes, dual indexes, and Phusion Hot Start polymerase.
6. Paired-end 100-bp sequencing on Illumina HiSeq instruments. Plasma cfDNA was not mechanically sheared.

For direct replay, use the paper and supplement as the operational source and record every unavailable historical component.

## Prospective collection profile

Before recruitment, lock one tube branch for all groups:

- **Rapid-processing branch:** K2EDTA blood with a locally validated interval to plasma separation that fits the anchor study's same-day design.
- **Stabilization-tube branch:** one named cfDNA stabilization tube with its current official instructions and a locally locked processing window.

Use the same branch across outcome groups. If multiple sites require multiple branches, stratify and balance them prospectively and retain tube type as a mandatory metadata field.

## Plasma and extraction checkpoints

- Perform the two-stage plasma separation consistently across groups and record relative centrifugal force, duration, temperature, brake setting, and transfer volume.
- Store plasma in labeled low-binding aliquots at the locked temperature; record freeze-thaw count.
- Use one extraction protocol revision across the primary cohort. Record plasma input, carrier use, elution volume, extraction batch, and negative extraction control.
- Assess cfDNA yield and fragment profile before library preparation. Flag visible high-molecular-weight contamination for review.

## Library checkpoints

- Use a paired-end cfDNA-compatible WGS library method without deliberate DNA shearing.
- Record cfDNA input, reaction scaling, adapter/index identity, amplification cycles, bead ratios, library yield, and fragment distribution.
- Include extraction blanks and library negatives at a predeclared cadence.
- Balance case/control status across library plates, operators, and sequencing runs.

## Permitted deviations

A current library kit, platform, or stabilization tube may replace a historical component for a prospective study only when its identity and manual revision are locked before the cohort is processed. Run a bridged pilot containing representative samples across the compared protocol branches and compare library yield, duplication, insert-size distribution, coverage uniformity, regional fragmentation, and end-motif profiles.
