import csv
import logging
import re

log = logging.getLogger()

CHROMOSOMES = re.compile(r"^(chr)?([0-9]+|X|Y)$")


def get_cosmic_genes(cosmic_file):
    """Gene symbols in the "Translocation Name" column of a COSMIC fusion export,
    e.g. "CCDC6{ENST00000263102}:r.1_535_RET{ENST00000355710}:r.2369_5659" gives CCDC6 and RET.
    A few names carry a prefix in front of the gene symbol: "o" for inserted sequence (oACTB)
    or the end of an unseparated position (2229+2522ALK); the prefix is removed."""
    genes = set()
    for row in csv.DictReader(cosmic_file, delimiter="\t"):
        for gene in re.findall(r"(?:^|_)([^_{}]+)\{", row["Translocation Name"] or ""):
            gene = re.sub(r"^[0-9+\-?*]+", "", gene)
            gene = re.sub(r"^o(?=[A-Z0-9])", "", gene)
            if gene != "":
                genes.add(gene)
    return genes


def get_gene_regions(ref_genes_file, genes):
    """Regions (chrom, txStart, txEnd) of all transcripts of the genes in a UCSC refGene table,
    restricted to chromosomes 1-22, X and Y, with or without the chr prefix. Returns the regions and the genes that were found."""
    regions = []
    found = set()
    for line in ref_genes_file:
        columns = line.rstrip("\n").split("\t")
        if len(columns) < 13 or not columns[4].isdigit():
            continue
        chrom, tx_start, tx_end, gene = columns[2], int(columns[4]), int(columns[5]), columns[12]
        if gene in genes and CHROMOSOMES.match(chrom):
            regions.append((chrom, tx_start, tx_end))
            found.add(gene)
    return regions, found


def pad_and_merge(regions, padding):
    """Pad each region on both sides and merge overlapping or adjacent regions."""
    merged = []
    for chrom, start, end in sorted((c, max(0, s - padding), e + padding) for c, s, e in regions):
        if merged and merged[-1][0] == chrom and start <= merged[-1][2]:
            merged[-1][2] = max(merged[-1][2], end)
        else:
            merged.append([chrom, start, end])
    return [tuple(region) for region in merged]


def create_target_bed(cosmic_file, ref_genes_file, bed_file, extra_genes, padding):
    genes = get_cosmic_genes(cosmic_file) | set(extra_genes)
    regions, found = get_gene_regions(ref_genes_file, genes)
    missing = sorted(genes - found)
    log.info(f"{len(genes)} genes, {len(found)} found in the gene file")
    if missing:
        log.warning(f"{len(missing)} genes not found in the gene file: {' '.join(missing)}")
    if not regions:
        raise ValueError(f"None of the {len(genes)} fusion genes were found on chromosomes 1-22, X or Y in the gene file")
    bed = pad_and_merge(regions, padding)
    for chrom, start, end in bed:
        bed_file.write(f"{chrom}\t{start}\t{end}\n")
    return bed


if __name__ == "__main__":
    logging.basicConfig(filename=snakemake.log[0], level=logging.INFO, format="%(levelname)s: %(message)s")
    with open(snakemake.input.cosmic) as cosmic_file, open(snakemake.input.ref_genes) as ref_genes_file, \
            open(snakemake.output.bed, "w") as bed_file:
        create_target_bed(
            cosmic_file,
            ref_genes_file,
            bed_file,
            snakemake.params.extra_genes,
            int(snakemake.params.padding),
        )
