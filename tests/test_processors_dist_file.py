import json
import pathlib
import unittest

import pytest

from carbon_txt.processors.dist_file import DataPoint, GreenwebDISTFileProcessor, NoMatchingDatapointsError

class TestGreenwebDISTFileProcessor(unittest.TestCase):

    @pytest.fixture(autouse=True)
    def setup_httpx_mock(self, httpx_mock):
        filename = pathlib.Path(__file__).parent / "fixtures" / "dist.json"
        with open(filename) as f:
            content = f.read()
        self.content = json.loads(content)
        self.httpx_mock = httpx_mock
        self.url = "https://example.com/dist.json"
        self.httpx_mock.add_response(
            method="GET",
            url=self.url,
            content=content,
            status_code=200,
            headers={"content-type": "application/json"}
        )
        schema_filename = pathlib.Path(__file__).parent / "fixtures" / "dist-schema.json"
        schema_url = "https://dist.greenweb.org/schema/dist/dist-v0.0.1.json"
        with open(schema_filename) as f:
            schema_content = f.read()
        self.httpx_mock.add_response(
            method="GET",
            url=schema_url,
            content=schema_content,
            status_code=200,
            headers={"content-type": "application/json"}
        )

    def test_parses_dist_file(self):
        """
        Test that the parser extracts carbon impacts from a a valid DIST file.
        """
        # GIVEN a valid DIST file url
        processor = GreenwebDISTFileProcessor(file_url=self.url)
        # WHEN I extract its impacts
        impacts = processor.get_impacts()
        # THEN each carbon impact in the file is represented
        assert len(impacts) == len(self.content["report"]["impacts"]["carbon"])
        for (impact, data) in zip(impacts, self.content["report"]["impacts"]["carbon"]):
            if isinstance(impact, DataPoint):
                # AND each carbon impact with a value exposes its value
                assert impact.value == data["value"]
                # AND each carbon impact with a value exposes its unit
                assert impact.unit == data["unit"]
                # AND each carbon impact with a value exposes its categories
                for category in data["categories"]:
                    assert category in impact.name
                # AND each carbon impact with a value exposes the reporting period of the file
                assert impact.start_date.isoformat() == self.content["report"]["reporting_period"]["from"]
                assert impact.end_date.isoformat() == self.content["report"]["reporting_period"]["to"]

            if isinstance(impact, NoMatchingDatapointsError):
                # AND each carbon impact without a value is expressed as NoMatchingDataPointsError
                assert data["value"] == None
                # AND the error includes the corresponding cartegories.
                for category in data["categories"]:
                    assert category in impact.short_code
