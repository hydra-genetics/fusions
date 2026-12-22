# Softwares used in the biomarker module

## [arriba](https://github.com/suhrig/arriba)
Call fusions in RNA data. Uses STAR aligner with only one pass alignment giving it low execution time. 

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__arriba__arriba#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__arriba__arriba#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__arriba#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__arriba#

---

## [arriba_draw_fusion](https://github.com/suhrig/arriba)
Produces illustation in pdf-format of the fusions called by arriba. The illustrations show coverage, support, direction, exon numbers, and known protein domains.

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__arriba__arriba_draw_fusion#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__arriba__arriba_draw_fusion#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__arriba_draw_fusion#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__arriba_draw_fusion#

---

## [filter_report_fuseq_wes](https://github.com/hydra-genetics/fusions/blob/develop/workflow/scripts/filter_report_fuseq_wes.py)
Python script for filtering and annotation of called fusions by fuseq_wes.

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__fuseq_wes__filter_report_fuseq_wes#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__fuseq_wes__filter_report_fuseq_wes#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__filter_report_fuseq_wes#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__filter_report_fuseq_wes#

---

## [fuseq_wes](https://github.com/nghiavtr/FuSeq_WES)
Call fusions in DNA data. Long execution time (single threaded) and memory heavy.

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__fuseq_wes__fuseq_wes#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__fuseq_wes__fuseq_wes#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__fuseq_wes#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__fuseq_wes#

---

## [fusioncatcher](https://github.com/ndaniel/fusioncatcher)
Call fusions in RNA data. The program has high sensitivity but also generated many false positives. FusionCatcher is also very computer intensive.

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__fusioncatcher__fusioncatcher#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__fusioncatcher__fusioncatcher#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__fusioncatcher#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__fusioncatcher#

---

## [gene_fuse](https://github.com/OpenGene/GeneFuse)
Call DNA fusions from short reads fastq-files. Only analyses specific genes that both have to be in the fusion to be called. Including large sets of genes give very long execution times.

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__gene_fuse__gene_fuse#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__gene_fuse__gene_fuse#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__gene_fuse#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__gene_fuse#

---

## gene_fuse_report
Simple filter of the DNA fusions called by gene_fuse based on the number of uniquely supporting reads. More advanced filtering can be needed depending on the panel used.

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__gene_fuse__gene_fuse_report#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__gene_fuse__gene_fuse_report#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__gene_fuse_report#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__gene_fuse_report#

---

## [juli_call](https://github.com/sgilab/JuLI)
Call fusions in DNA data. By default JuLI searches the whole genome. With `target_bed` set, for example to the
output of [juli_target_bed](#juli_target_bed), JuLI only reads the regions in the bed file, which makes it much faster.
Only fusions with both breakpoints inside the bed regions can then be found.

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__juli__juli_call#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__juli__juli_call#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__juli_call#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__juli_call#

---

## [juli_annotate](https://github.com/sgilab/JuLI)
Annotated fusions called in DNA data by JuLI.

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__juli__juli_annotate#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__juli__juli_annotate#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__juli_annotate#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__juli_annotate#

---

## [juli_filter](https://github.com/hydra-genetics/fusions/blob/develop/workflow/scripts/filter_juli.py)
Filter fusions called in DNA data by JuLI. By default only fusions with a COSMIC annotation are kept. With
`any_partner_introns`, in-frame fusions of a listed 3' gene with any 5' partner are also kept, if the break in the 3' gene
is in one of the listed introns, e.g. BRAF introns 7-10 where the kinase domain is retained. Known artefact breakpoints
can be excluded from this with `any_partner_skip_regions`. JuLI only calls fusions with both breaks inside the
`target_bed` of juli_call, so a new 5' partner can only be found if it is inside that bed: use any_partner_introns with
a genome-wide run or a bed that covers all genes, not with the output of [juli_target_bed](#juli_target_bed), which
only covers the genes of the COSMIC fusion export.

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__juli__juli_filter#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__juli__juli_filter#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__juli_filter#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__juli_filter#

---

## [juli_target_bed](https://github.com/hydra-genetics/fusions/blob/develop/workflow/scripts/juli_target_bed.py)
Create a bed file for the `target_bed` of juli_call from the genes of all fusions in the COSMIC fusion export used by
juli_annotate, plus `extra_genes`. Each gene (all transcripts in the refGene file) is padded and overlapping regions are
merged. juli_filter with `cosmic_filter` only keeps fusions where both genes are part of the same COSMIC fusion, so
both breakpoints of every reported fusion lie inside this bed. Genes that COSMIC lists under an old symbol can be added
with their current symbol in `extra_genes`; genes missing from the refGene file are listed in the log.

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__juli__juli_target_bed#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__juli__juli_target_bed#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__juli_target_bed#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__juli_target_bed#

---

## [star_fusion](https://github.com/STAR-Fusion/STAR-Fusion)
Call fusions in RNA data. The program uses STAR internally for alignment. Additional filtering is recommended. 

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__star_fusion__star_fusion#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__star_fusion__star_fusion#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__star_fusion#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__star_fusion#


## [ctat_splicing_call](https://github.com/TrinityCTAT/CTAT-SPLICING)
Uses CTAT-Splicing to find cancer relevant introns with abnormal splicing, like MET exon 14 skipping and EGFR exon deletions.

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__ctat_splicing__ctat_splicing_call#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__ctat_splicing__ctat_splicing_call#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__ctat_splicing_call#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__ctat_splicing_call#

## [ctat_splicing_filter](https://github.com/hydra-genetics/fusions/blob/develop/workflow/scripts/ctat_splicing_filter.py)
Filter CTAT‑Splicing results using a user‑defined filter file. If no filter file is provided, no filtering is performed.
The format of the filter file is 'gene\tvariant_name\tnr_unique_reads'. Variant_name can be left empty to get all records for that gene. Variant name can also be a list separated by ','. No filtering is performed if nr_unique_reads is set to 0.

### :snake: Rule

#SNAKEMAKE_RULE_SOURCE__ctat_splicing__ctat_splicing_filter#

#### :left_right_arrow: input / output files

#SNAKEMAKE_RULE_TABLE__ctat_splicing__ctat_splicing_filter#

### :wrench: Configuration

#### Software settings (`config.yaml`)

#CONFIGSCHEMA__ctat_splicing_filter#

#### Resources settings (`resources.yaml`)

#RESOURCESSCHEMA__ctat_splicing_filter#
