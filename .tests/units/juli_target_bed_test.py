import io
import os
import sys
import unittest

TEST_DIR = os.path.dirname(os.path.abspath(__file__))
SCRIPT_DIR = os.path.abspath(os.path.join(TEST_DIR, "../../workflow/scripts"))
sys.path.insert(0, SCRIPT_DIR)

from juli_target_bed import create_target_bed, get_cosmic_genes, pad_and_merge  # noqa: E402

COSMIC = os.path.join(TEST_DIR, "juli/juli_target_bed_test.cosmic.tsv")
REF_GENES = os.path.join(TEST_DIR, "juli/juli_target_bed_test.refGene.txt")


class TestJuliTargetBed(unittest.TestCase):
    def test_get_cosmic_genes(self):
        with open(COSMIC) as cosmic_file:
            genes = get_cosmic_genes(cosmic_file)
        self.assertEqual(genes, {"EML4", "ALK", "ACTB", "GLI1", "KIF5B", "RET"})

    def test_pad_and_merge(self):
        regions = [("chr2", 300, 400), ("chr2", 100, 200), ("chr2", 210, 250), ("chr1", 5, 10)]
        self.assertEqual(
            pad_and_merge(regions, 10),
            [("chr1", 0, 20), ("chr2", 90, 260), ("chr2", 290, 410)],
        )

    def test_create_target_bed(self):
        bed_file = io.StringIO()
        with open(COSMIC) as cosmic_file, open(REF_GENES) as ref_genes_file:
            bed = create_target_bed(cosmic_file, ref_genes_file, bed_file, ["NUTM1"], 10000)
        self.assertEqual(
            bed,
            [
                ("10", 32287938, 32355371),
                ("chr10", 43562516, 43635799),
                ("chr12", 57843917, 57876047),
                ("chr15", 34626000, 34657000),
                ("chr2", 29405639, 30154477),
                ("chr2", 42386489, 42610000),
                ("chr7", 5556778, 5580340),
            ],
        )
        self.assertEqual(bed_file.getvalue().splitlines()[0], "10\t32287938\t32355371")

    def test_create_target_bed_no_regions(self):
        bed_file = io.StringIO()
        with open(REF_GENES) as ref_genes_file, self.assertRaises(ValueError):
            create_target_bed(io.StringIO("Translocation Name\n"), ref_genes_file, bed_file, ["NOTAGENE"], 10000)
        self.assertEqual(bed_file.getvalue(), "")
