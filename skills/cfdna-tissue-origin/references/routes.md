# Tissue-origin routes

| Route | Biological target | Assay/reference | Core outputs |
|---|---|---|---|
| `origin-methylation-deconvolution` | cell-type contribution and tissue-specific cell death | targeted/genome-wide methylation plus reference methylomes | absolute or relative tissue contributions, marker-level QC |
| `origin-nucleosome-wps` | chromatin organization, tissue origin, and expression-related fragmentation | paired-end WGS plus loci/chromatin annotations | WPS, TSS coverage, nucleosome/fragment profiles |
| `origin-cfchip` | active gene-expression and cell-state programs | cfChIP-seq plus antibody-specific reference programs | enriched loci, program scores, cell-state evidence |

## Methylation deconvolution branch

Lock reference cell types, marker discovery independence, assay compatibility, conversion/recovery QC, deconvolution model, compositional constraints, and absolute-quantity calculation when used.

## Nucleosome/WPS branch

Lock fragment reconstruction, length range, WPS or coverage definition, window, smoothing, normalization, loci, masks, and depth. Validate one local interval before aggregate profiles.

## cfChIP branch

Lock histone mark/antibody, immunoprecipitation protocol, spike-in/background controls, unique-fragment depth, peak/program definitions, reference annotations, and batch controls.
