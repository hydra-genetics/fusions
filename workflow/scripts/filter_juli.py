import logging
import re

log = logging.getLogger()

INFRAME = {"Inframe", "Possible_Inframe"}


def parse_regions(regions):
    """Regions given as "chr:pos" or "chr:start-end", returned as (chrom without chr prefix, start, end)."""
    parsed = []
    for region in regions or []:
        try:
            chrom, positions = region.rsplit(":", 1)
            start, _, end = positions.replace(",", "").partition("-")
            parsed.append((re.sub(r"^chr", "", chrom), int(start), int(end or start)))
        except ValueError:
            raise ValueError(f"invalid any_partner_skip_regions entry {region!r}: expected chr:pos or chr:start-end") from None
    return parsed


def in_regions(chrom, position, regions):
    chrom = re.sub(r"^chr", "", chrom)
    return any(chrom == c and start <= int(position) <= end for c, start, end in regions)


def is_any_partner_fusion(columns, any_partner_introns, skip_regions=()):
    """True for an in-frame fusion with a gene in any_partner_introns as 3' partner, a different gene as 5' partner,
    and the 3' break in one of the listed introns of that gene (an empty list allows any intron).
    The intron is read from the InfoA/InfoB annotation, e.g. NM_004304_Intron(19/28)_Frame(1).
    Fusions with a break in one of the skip regions (from parse_regions), such as known artefact positions, are not kept."""
    if not any_partner_introns or columns["Frame"] not in INFRAME:
        return False
    for chrom, position in ((columns["ChrA"], columns["BreakA"]), (columns["ChrB"], columns["BreakB"])):
        if in_regions(chrom, position, skip_regions):
            return False
    genes = columns["Direction"].split("->")
    if len(genes) != 2:
        return False
    gene5, gene3 = genes
    if gene3 not in any_partner_introns or gene5 in ("", gene3) or gene5.startswith("Flanking_"):
        return False
    info3 = columns["InfoA"] if columns["GeneA"] == gene3 else columns["InfoB"]
    intron = re.search(r"_Intron\((\d+)/\d+\)", info3)
    if intron is None:
        return False
    introns = any_partner_introns[gene3] or []
    return len(introns) == 0 or int(intron.group(1)) in introns


def filter_fusions(in_file, out_file, cosmic_filter, discordant_limit, split_reads_limit, total_support_limit,
                   any_partner_introns=None, any_partner_skip_regions=None):
    skip_regions = parse_regions(any_partner_skip_regions)
    results = []
    header_list = next(in_file).rstrip().split("\t")
    out_file.write(header_list[0])
    for h in header_list[1:]:
        out_file.write(f"\t{h}")
    out_file.write(f"\n")
    for fusion in in_file:
        columns = {k: v for k, v in zip(header_list, fusion.strip("\n").split("\t"))}
        cosmic = columns["Cosmic"]
        if cosmic == "" and cosmic_filter is True and not is_any_partner_fusion(columns, any_partner_introns, skip_regions):
            continue
        discordant = int(columns["DisA"]) + int(columns["DisB"])
        split = int(columns["SplitA"]) + int(columns["SplitB"])
        total_support = discordant + split
        if discordant < discordant_limit or split < split_reads_limit or total_support < total_support_limit:
            continue
        out_file.write(fusion)
        results.append(fusion)
    return results


if __name__ == "__main__":
    log = snakemake.log_fmt_shell(stdout=False, stderr=True)
    in_file = open(snakemake.input.fusions)
    out_file = open(snakemake.output.fusions, "w")
    cosmic_filter = snakemake.params.cosmic_filter
    discordant_limit = int(snakemake.params.discordant_limit)
    split_reads_limit = int(snakemake.params.split_reads_limit)
    total_support_limit = int(snakemake.params.total_support_limit)
    any_partner_introns = snakemake.params.any_partner_introns
    any_partner_skip_regions = snakemake.params.any_partner_skip_regions

    results = filter_fusions(
        in_file,
        out_file,
        cosmic_filter,
        discordant_limit,
        split_reads_limit,
        total_support_limit,
        any_partner_introns,
        any_partner_skip_regions,
    )

    in_file.close()
    out_file.close()
