from decimal import Decimal
import json
from pathlib import Path
import unittest

from build_teaching_evaluations import parse_table, QUESTIONS, SERIES, summarize


def sample_table(reverse_benchmarks=False):
    benchmarks = ["School/College\nMedian", "Univ-wide\nMedian"]
    medians = ["4.6", "4.7"]
    if reverse_benchmarks:
        benchmarks.reverse()
        medians.reverse()
    header = ["", "SA", "A", "N", "D", "SD", "N/A", "Your\nMedian", *benchmarks]
    rows = [[f"Lonjezo Sithole {label} ({question})", "8", "2", "0", "0", "0", "0", "4.9", *medians]
            for question, label in QUESTIONS.items()]
    return [header, *rows]


class TeachingEvaluationTests(unittest.TestCase):
    def test_reordered_benchmark_columns(self):
        self.assertEqual(parse_table(sample_table()), parse_table(sample_table(True)))

    def test_wrapped_pdf_cells(self):
        table = sample_table()
        row = table[1]
        table[1] = ["\n".join(row), *([None] * 9)]
        self.assertEqual(parse_table(table), parse_table(sample_table()))

    def test_rejects_missing_item(self):
        with self.assertRaises(ValueError):
            parse_table(sample_table()[:-1])

    def test_rejects_wrong_instructor(self):
        table = sample_table()
        table[1][0] = table[1][0].replace("Lonjezo Sithole", "Another instructor")
        with self.assertRaises(ValueError):
            parse_table(table)

    def test_rejects_invalid_median(self):
        table = sample_table()
        table[1][7] = "6.0"
        with self.assertRaises(ValueError):
            parse_table(table)

    def test_equal_section_weighting_and_rounding(self):
        values = parse_table(sample_table())
        changed = {question: dict(scores, personal=Decimal("4.8")) for question, scores in values.items()}
        reports = [{"course": "503", "year": "2023", "term": "FA", "values": scores}
                   for scores in [values, values, values, changed]]
        rows = summarize(reports)["groups"][0]["rows"]
        self.assertTrue(all(row["personal"] == "4.88" for row in rows))
        self.assertTrue(all(row["college"] == "4.60" for row in rows))

    def test_saved_chart_data(self):
        root = Path(__file__).resolve().parents[1]
        data = json.loads((root / "data/teaching_evaluations.json").read_text())
        self.assertEqual([group["id"] for group in data["groups"]], ["phd", "masters", "undergraduate"])
        for group in data["groups"]:
            self.assertEqual([row["question"] for row in group["rows"]], list(QUESTIONS))
            for row in group["rows"]:
                for series in SERIES:
                    self.assertTrue(1 <= Decimal(row[series]) <= 5)
        research = (root / "content/research.md").read_text(encoding="utf-8")
        paper_links = {
            "Multimargin Selection in Leniency Designs":
                "/uploads/JMP.pdf",
            "A Locally Robust Semiparametric Approach to Examiner IV Designs":
                "/uploads/Examiner_IV.pdf",
            "Nonparametric Testability of Slutsky Symmetry":
                "https://arxiv.org/abs/2505.05603",
        }
        for title, url in paper_links.items():
            self.assertIn(f"> #### [{title}]({url}", research)
        for anchor in ["multi-margin-selection-in-leniency-designs",
                       "a-locally-robust-semiparametric-approach-to-examiner-iv-designs",
                       "nonparametric-testability-of-slutsky-symmetry"]:
            self.assertIn(f"{{#{anchor}}}", research)
        self.assertNotIn("**Status:** Job Market Paper", research)
        self.assertNotIn("(Job Market Paper)", research)
        self.assertEqual(
            [line for line in research.splitlines() if line.startswith("### ")],
            ["### Job Market Paper", "### Other Working Papers {#working-papers}", "### Work in Progress"],
        )
        self.assertNotIn("**Links:**", research)
        self.assertEqual(research.count("**Status:** Draft Coming Soon"), 1)
        self.assertNotIn("New Draft Coming", research)
        self.assertNotIn("151819-21912225.html", research)
        self.assertEqual(research.count('<details class="paper-abstract">'), 4)
        jmp = research.split("### Job Market Paper\n", 1)[1].split("### Other Working Papers", 1)[0]
        self.assertEqual(jmp.count("> #### "), 1)
        self.assertIn("> #### [Multimargin Selection in Leniency Designs](/uploads/JMP.pdf)", jmp)
        self.assertNotIn("**Status:**", jmp)
        self.assertNotIn("Draft Coming", jmp)
        self.assertNotIn("First posted:", jmp)
        self.assertIn("the IV estimand decomposes as a weighted sum of average treatment effects across the latent regimes", jmp)
        self.assertTrue((root / "static/uploads/JMP.pdf").read_bytes().startswith(b"%PDF-"))
        self.assertIn("<summary>Abstract</summary>", jmp)
        self.assertIn("Leniency designs exploit quasi-random assignment of cases", jmp)
        self.assertIn("If any weight is negative, the IV estimand loses its weakly causal interpretation.", jmp)

    def test_examiner_paper_links_latest_pdf_and_arxiv(self):
        root = Path(__file__).resolve().parents[1]
        research = (root / "content/research.md").read_text(encoding="utf-8")
        paper = research.split("> #### [A Locally Robust", 1)[1]
        paper = paper.split("> #### [Nonparametric Testability", 1)[0]
        self.assertIn("Approach to Examiner IV Designs](/uploads/Examiner_IV.pdf)", paper)
        self.assertIn("[arXiv version](https://arxiv.org/abs/2404.19144)", paper)
        self.assertIn("**Status:** Reject and Resubmit, Journal of Econometrics", paper)
        self.assertIn("**Award:** 2024 Outstanding Third Year Paper Prize", paper)
        self.assertIn("<summary>Abstract</summary>", paper)
        self.assertIn("<p>Examiner IV designs exploit quasi-random assignment of cases", paper)
        self.assertIn("a locally robust semiparametric estimator for the oracle examiner IV ratio", paper)
        self.assertIn("The estimator comes from a Neyman orthogonal score", paper)
        self.assertIn("Double cross-fitting breaks correlation between estimation errors", paper)
        self.assertIn("asymptotically normal and semiparametrically efficient.", paper)
        self.assertIn("from <em>o</em>(&radic;<em>n</em>) with ordinary cross-fitting to <em>o</em>(<em>n</em>) under suitable design and approximation conditions.", paper)
        self.assertIn("I study the estimator&rsquo;s finite-sample behavior in Monte Carlo simulations and apply it to US patent examiners.</p>", paper)
        self.assertNotIn("remains valid under misspecification", paper)
        self.assertEqual(research.count("https://arxiv.org/abs/2404.19144"), 1)
        self.assertTrue((root / "static/uploads/Examiner_IV.pdf").read_bytes().startswith(b"%PDF-"))

    def test_ordered_treatment_paper_has_collapsed_abstract(self):
        root = Path(__file__).resolve().parents[1]
        research = (root / "content/research.md").read_text(encoding="utf-8")
        paper = research.split("> #### Anatomy of the First Stage with Ordered Treatments", 1)[1]
        paper = paper.split("### Work in Progress", 1)[0]
        self.assertIn("> **Status:** Draft Coming Soon", paper.splitlines())
        self.assertIn('<details class="paper-abstract">', paper)
        self.assertIn("<summary>Abstract</summary>", paper)
        self.assertIn("A binary instrument can move different people across different thresholds", paper)
        self.assertIn("If, conditional on baseline covariates, every treatment level occurs under both instrument values", paper)
        self.assertIn("neither the overlap between crossing populations nor the proportion whose treatment changes is identified.", paper)
        self.assertIn("The unobserved first stages cannot vary independently, because a person moving between two treatment levels crosses every threshold in between.", paper)
        self.assertIn("this set bounds the weights on causal responses at each treatment increment", paper)
        self.assertIn("the Wald estimand based on the original treatment levels.", paper)
        self.assertNotIn("IV coefficient", paper)
        self.assertIn("For finitely many prespecified bounds on linear combinations of first stages, I construct simultaneous confidence intervals valid even at category probabilities where the bounds are nondifferentiable.", paper)
        self.assertIn("In an application to Project STAR, the estimated upper bound on the fourth-year weight is 0.27", paper)
        self.assertIn("using only an indicator for any small-class participation, compared with 0.53 from separate first-stage bounds.</p>", paper)
        self.assertNotIn("I assess the finite-sample performance", paper)
        self.assertNotIn("In Project STAR,", paper)
        self.assertNotIn("theoretical performance", paper)
        self.assertNotIn("by 0.27, whereas separate first-stage bounds permit 0.53", paper)
        self.assertIn("</details>", paper)
        self.assertNotIn(" open", paper)


if __name__ == "__main__":
    unittest.main()
