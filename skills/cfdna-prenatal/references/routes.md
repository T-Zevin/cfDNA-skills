# Prenatal routes

| Route | Prefer when | Essential information | Core outputs |
|---|---|---|---|
| `prenatal-lowpass-wgs` | chromosome dosage and fetal-fraction research | gestational metadata, maternal plasma, low-pass WGS | chromosome-level scores, fetal fraction, QC/no-result status |
| `prenatal-snp-based` | allelic/haplotype inference is required | maternal genotype and optional paternal/proband information | fetal genotype/haplotype likelihoods, fetal fraction, QC |
| `prenatal-monogenic` | a familial pathogenic variant or locus is known | variant, parental genotypes, inheritance model, reference family information | variant/haplotype evidence and research classification |

## Low-pass WGS branch

Lock reference build, binning, GC correction, chromosome normalization, fetal-fraction method, score/threshold definition, multiple-gestation policy, and no-result criteria.

## SNP branch

Lock marker panel, allele model, parental genotype quality, recombination/haplotype assumptions, contamination handling, fetal-fraction model, and inference thresholds.

## Monogenic branch

Lock familial variant identity, phase source, relative mutation/haplotype dosage method, molecular depth, error model, inheritance model, and confirmatory reference outcome.
