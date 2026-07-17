nextflow.enable.dsl=2

def requireParameter(value, name) {
    if (!value) {
        error "Missing required parameter --${name}"
    }
}

requireParameter(params.manifest, 'manifest')
requireParameter(params.reference_bundle, 'reference-bundle')

process FASTP {
    tag "${sample_id}"
    publishDir "${params.outdir}/trimmed", mode: 'copy', overwrite: true
    conda "${projectDir}/environment.yml"

    input:
    tuple val(sample_id), path(read1), path(read2)

    output:
    tuple val(sample_id), path("${sample_id}.R1.clean.fastq.gz"), path("${sample_id}.R2.clean.fastq.gz"), emit: reads
    path "${sample_id}.fastp.json", emit: json
    path "${sample_id}.fastp.html", emit: html

    script:
    """
    fastp \\
      --in1 ${read1} --in2 ${read2} \\
      --out1 ${sample_id}.R1.clean.fastq.gz \\
      --out2 ${sample_id}.R2.clean.fastq.gz \\
      --detect_adapter_for_pe \\
      --thread ${task.cpus} \\
      --json ${sample_id}.fastp.json \\
      --html ${sample_id}.fastp.html
    """
}

process ALIGN {
    tag "${sample_id}"
    publishDir "${params.outdir}/alignment", mode: 'copy', overwrite: true
    conda "${projectDir}/environment.yml"

    input:
    tuple val(sample_id), path(read1), path(read2)
    path reference_bundle

    output:
    tuple val(sample_id), path("${sample_id}.bam"), path("${sample_id}.bam.bai"), emit: bam

    script:
    def reference = "${reference_bundle}/${params.reference_fasta}"
    """
    bwa-mem2 mem -t ${task.cpus} -R '@RG\\tID:${sample_id}\\tSM:${sample_id}\\tPL:ILLUMINA' \\
      ${reference} ${read1} ${read2} \\
      | samtools sort -@ ${task.cpus} -o ${sample_id}.bam -
    samtools index -@ ${task.cpus} ${sample_id}.bam
    """
}

process BAM_QC {
    tag "${sample_id}"
    publishDir "${params.outdir}/qc/alignment", mode: 'copy', overwrite: true
    conda "${projectDir}/environment.yml"

    input:
    tuple val(sample_id), path(bam), path(bai)

    output:
    path "${sample_id}.flagstat.txt", emit: flagstat
    path "${sample_id}.mosdepth.summary.txt", emit: summary
    path "${sample_id}.mosdepth.global.dist.txt", emit: distribution

    script:
    """
    samtools flagstat -@ ${task.cpus} ${bam} > ${sample_id}.flagstat.txt
    mosdepth --threads ${task.cpus} --no-per-base ${sample_id}.mosdepth ${bam}
    """
}

process FRAGMENTOMICS {
    tag "${sample_id}"
    publishDir "${params.outdir}/features", mode: 'copy', overwrite: true
    conda "${projectDir}/environment.yml"

    input:
    tuple val(sample_id), path(bam), path(bai)
    path reference_bundle

    output:
    path "${sample_id}.fragment-length.tsv"
    path "${sample_id}.delfi.tsv"
    path "${sample_id}.end-motifs.tsv"

    script:
    def reference = "${reference_bundle}/${params.reference_2bit}"
    def chromSizes = "${reference_bundle}/${params.chrom_sizes}"
    def bins = "${reference_bundle}/${params.delfi_bins}"
    """
    finaletoolkit frag-length-bins ${bam} \\
      --min-length 50 --max-length 500 --bin-size 1 --summary-stats -q 30 \\
      -o ${sample_id}.fragment-length.tsv
    finaletoolkit delfi ${bam} ${chromSizes} ${reference} ${bins} \\
      -g ${params.gap_file} -q 30 -t ${task.cpus} \\
      -o ${sample_id}.delfi.tsv
    finaletoolkit end-motifs ${bam} ${reference} \\
      -k 4 --min-length 50 -q 30 -t ${task.cpus} \\
      -o ${sample_id}.end-motifs.tsv
    """
}

process WPS {
    tag "${sample_id}"
    publishDir "${params.outdir}/features/wps", mode: 'copy', overwrite: true
    conda "${projectDir}/environment.yml"

    input:
    tuple val(sample_id), path(bam), path(bai)
    path reference_bundle

    output:
    path "${sample_id}.wps.bw"

    script:
    def chromSizes = "${reference_bundle}/${params.chrom_sizes}"
    def regions = "${reference_bundle}/${params.wps_regions}"
    """
    finaletoolkit wps ${bam} ${regions} \\
      --chrom-sizes ${chromSizes} -W 120 --min-length 120 --max-length 180 \\
      -q 30 -t ${task.cpus} -o ${sample_id}.wps.bw
    """
}

process MULTIQC {
    publishDir "${params.outdir}/reports", mode: 'copy', overwrite: true
    conda "${projectDir}/environment.yml"

    input:
    path fastp_json
    path fastp_html
    path bam_flagstat
    path mosdepth_summary
    path mosdepth_distribution

    output:
    path "multiqc_report.html"
    path "multiqc_data"

    script:
    """
    multiqc . --force --filename multiqc_report.html
    """
}

workflow {
    def manifestFile = file(params.manifest, checkIfExists: true)
    def manifestDirectory = manifestFile.parent
    samples = Channel
        .fromPath(manifestFile)
        .splitCsv(header: true)
        .map { row ->
            def r1 = new File(row.fastq_r1 as String)
            def r2 = new File(row.fastq_r2 as String)
            if (!r1.isAbsolute()) r1 = new File(manifestDirectory.toString(), row.fastq_r1 as String)
            if (!r2.isAbsolute()) r2 = new File(manifestDirectory.toString(), row.fastq_r2 as String)
            tuple(row.sample_id as String, file(r1, checkIfExists: true), file(r2, checkIfExists: true))
        }
    referenceBundle = Channel.value(file(params.reference_bundle, checkIfExists: true))
    trimmed = FASTP(samples)
    aligned = ALIGN(trimmed.reads, referenceBundle)
    alignmentQc = BAM_QC(aligned.bam)
    FRAGMENTOMICS(aligned.bam, referenceBundle)
    if (params.run_wps) {
        if (!params.wps_regions) error 'Set --wps-regions and include it in the reference bundle when --run-wps is true'
        WPS(aligned.bam, referenceBundle)
    }
    MULTIQC(
        trimmed.json.collect(),
        trimmed.html.collect(),
        alignmentQc.flagstat.collect(),
        alignmentQc.summary.collect(),
        alignmentQc.distribution.collect()
    )
}
