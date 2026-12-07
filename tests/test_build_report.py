import unittest

from build_report import check_build_requirements, tex_distribution_for


class TexDistributionTests(unittest.TestCase):
    def test_selects_distribution_for_supported_platforms(self):
        expected = {
            "Linux": "TeX Live",
            "Darwin": "MacTeX",
            "Windows": "MiKTeX",
        }
        for system, distribution in expected.items():
            with self.subTest(system=system):
                self.assertEqual(tex_distribution_for(system), distribution)

    def test_rejects_unsupported_platform(self):
        with self.assertRaisesRegex(ValueError, "FreeBSD"):
            tex_distribution_for("FreeBSD")

    def test_reports_missing_build_tools(self):
        found = {"xelatex", "latexmk", "pandoc", "bash"}
        distribution, missing = check_build_requirements(
            "Windows", which=lambda command: command if command in found else None
        )
        self.assertEqual(distribution, "MiKTeX")
        self.assertEqual(missing, ["biber"])

    def test_windows_requires_bash_runner(self):
        found = {"xelatex", "latexmk", "biber", "pandoc"}
        _, missing = check_build_requirements(
            "Windows", which=lambda command: command if command in found else None
        )
        self.assertEqual(missing, ["bash"])


if __name__ == "__main__":
    unittest.main()
