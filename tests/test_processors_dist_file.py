import json
import pathlib
import unittest

import pytest

from carbon_txt.processors.dist_file import (
    DataPoint,
    GreenwebDISTFileProcessor,
    NoMatchingDatapointsError,
)


class TestGreenwebDISTFileProcessor(unittest.TestCase):
    @pytest.fixture(autouse=True)
    def setup_httpx_mock(self, httpx_mock):
        self.httpx_mock = httpx_mock
        schema_filename = (
            pathlib.Path(__file__).parent / "fixtures" / "dist-schema.json"
        )
        schema_url = "https://dist.greenweb.org/schema/dist/dist-v0.0.1.json"
        with open(schema_filename) as f:
            schema_content = f.read()
        self.httpx_mock.add_response(
            method="GET",
            url=schema_url,
            content=schema_content,
            status_code=200,
            headers={"content-type": "application/json"},
            is_optional=True,
        )

    def setup_dist_file_fixture(self, filename):
        filename = pathlib.Path(__file__).parent / "fixtures" / filename
        with open(filename) as f:
            content = f.read()
        self.content = json.loads(content)
        self.url = "https://example.com/dist.json"
        self.httpx_mock.add_response(
            method="GET",
            url=self.url,
            content=content,
            status_code=200,
            headers={"content-type": "application/json"},
        )

    def test_parses_dist_file(self):
        """
        Test that the parser extracts carbon impacts from a a valid DIST file.
        """
        # GIVEN a valid DIST file url
        self.setup_dist_file_fixture("dist.json")
        processor = GreenwebDISTFileProcessor(file_url=self.url)
        # WHEN I extract its impacts
        impacts = processor.get_impacts()
        # THEN each carbon impact in the file is represented
        assert len(impacts) == len(self.content["report"]["impacts"]["carbon"])
        for impact, data in zip(impacts, self.content["report"]["impacts"]["carbon"]):
            if isinstance(impact, DataPoint):
                # AND each carbon impact with a value exposes its value
                assert impact.value == data["value"]
                # AND each carbon impact with a value exposes its unit
                assert impact.unit == data["unit"]
                # AND each carbon impact with a value exposes its categories
                for category in data["categories"]:
                    assert category in impact.name
                # AND each carbon impact with a value exposes the reporting period of the file
                assert (
                    impact.start_date.isoformat()
                    == self.content["report"]["reporting_period"]["from"]
                )
                assert (
                    impact.end_date.isoformat()
                    == self.content["report"]["reporting_period"]["to"]
                )

            if isinstance(impact, NoMatchingDatapointsError):
                # AND each carbon impact without a value is expressed as NoMatchingDataPointsError
                assert data["value"] == None
                # AND the error includes the corresponding cartegories.
                for category in data["categories"]:
                    assert category in impact.short_code

    def test_does_not_parse_non_dist_file(self):
        """
        Test that the parser halts cleanly on a json file which does not
        conform to the DIST schema.
        """
        # GIVEN an invalid DIST file url
        self.setup_dist_file_fixture("non-dist-json-file.json")
        logs = []
        processor = GreenwebDISTFileProcessor(file_url=self.url, logs=logs)
        # WHEN I extract its impacts
        impacts = processor.get_impacts()
        # THEN no impacts are returned
        assert len(impacts) == 0
        # AND a descriptive error message is logged
        assert any("does not reference a valid DIST schema" in line for line in logs)

    def test_does_not_parse_dist_file_with_invalid_dates(self):
        """
        Test that the parser halts cleanly on a DIST file with malformed dates.
        """
        # GIVEN a url for a DIST file with invalid dates
        self.setup_dist_file_fixture("dist-invalid-dates.json")
        logs = []
        processor = GreenwebDISTFileProcessor(file_url=self.url, logs=logs)
        # WHEN I extract its impacts
        impacts = processor.get_impacts()
        # THEN no impacts are returned
        assert len(impacts) == 0
        # AND a descriptive error message is logged
        assert any(
            "File does not conform to DIST schema: '31st Dec 2022' is not a 'date'"
            in line
            for line in logs
        )

    def test_does_not_parse_dist_file_with_invalid_values(self):
        """
        Test that the parser halts cleanly on a DIST file with malformed values.
        """
        # GIVEN a url for a DIST file with invalid values
        self.setup_dist_file_fixture("dist-invalid-values.json")
        logs = []
        processor = GreenwebDISTFileProcessor(file_url=self.url, logs=logs)
        # WHEN I extract its impacts
        impacts = processor.get_impacts()
        # THEN no impacts are returned
        assert len(impacts) == 0
        # AND a descriptive error message is logged
        assert any(
            "File does not conform to DIST schema: '10' is not of type 'number" in line
            for line in logs
        )

    def test_does_not_parse_dist_file_with_missing_dates(self):
        """
        Test that the parser halts cleanly on a DIST file with missing dates.
        """
        # GIVEN a url for a DIST file with missing dates
        self.setup_dist_file_fixture("dist-no-dates.json")
        logs = []
        processor = GreenwebDISTFileProcessor(file_url=self.url, logs=logs)
        # WHEN I extract its impacts
        impacts = processor.get_impacts()
        # THEN no impacts are returned
        assert len(impacts) == 0
        # AND a descriptive error message is logged
        assert any(
            "File does not conform to DIST schema: 'reporting_period' is a required property"
            in line
            for line in logs
        )
