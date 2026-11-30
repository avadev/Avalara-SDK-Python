"""Unit tests (no network) for how ApiClient serializes request models and
deserializes responses into the generated pydantic models."""
import json
import unittest
from datetime import date
from typing import List

from Avalara.SDK.api_client import ApiClient
from Avalara.SDK.configuration import Configuration
from Avalara.SDK.exceptions import ApiValueError
from Avalara.SDK.models.A1099.V2.issuer_response import IssuerResponse
from Avalara.SDK.models.CrossBorder.V1.classification_response import ClassificationResponse
from Avalara.SDK.models.CrossBorder.V1.tariff_search_request import TariffSearchRequest
from Avalara.SDK.models.CrossBorder.V1.tariff_snapshot import TariffSnapshot


class _Response:
    def __init__(self, body):
        self.data = json.dumps(body)

    def getheader(self, name):
        return None


CLASSIFICATION = {"destinationCountry": "US", "predictions": [{"hsCode": "6104420000", "confidence": 0.91}]}
SNAPSHOTS = [{"destinationCountry": "MY", "effectiveDate": "2026-11-30", "notInSpec": 1}]


class TestResponseDeserialization(unittest.TestCase):

    def client(self, **kwargs):
        return ApiClient(Configuration(environment="sandbox", **kwargs))

    def test_returns_raw_json_by_default(self):
        client = self.client()
        self.assertEqual(client.deserialize(_Response(CLASSIFICATION), (ClassificationResponse,), True), CLASSIFICATION)
        self.assertEqual(client.deserialize(_Response(SNAPSHOTS), (List[TariffSnapshot],), True), SNAPSHOTS)

    def test_default_does_not_validate_against_the_model(self):
        # A response that does not match its spec still comes back, as before.
        body = {"destinationCountry": 5}
        self.assertEqual(self.client().deserialize(_Response(body), (ClassificationResponse,), True), body)

    def test_return_models_builds_model(self):
        result = self.client(return_models=True).deserialize(_Response(CLASSIFICATION), (ClassificationResponse,), True)
        self.assertIsInstance(result, ClassificationResponse)
        self.assertEqual(result.destination_country, "US")
        self.assertEqual(result.predictions[0].hs_code, "6104420000")

    def test_return_models_builds_list_of_models(self):
        result = self.client(return_models=True).deserialize(_Response(SNAPSHOTS), (List[TariffSnapshot],), True)
        self.assertIsInstance(result[0], TariffSnapshot)
        self.assertEqual(result[0].effective_date, date(2026, 11, 30))
        self.assertEqual(result[0].additional_properties, {"notInSpec": 1})

    def test_return_models_applies_to_other_services(self):
        result = self.client(return_models=True).deserialize(_Response({"id": "1", "name": "Issuer"}), (IssuerResponse,), True)
        self.assertIsInstance(result, IssuerResponse)

    def test_primitive_responses_unchanged(self):
        for client in (self.client(), self.client(return_models=True)):
            self.assertEqual(client.deserialize(_Response("ok"), (str,), True), "ok")

    def test_return_models_raises_on_spec_mismatch(self):
        with self.assertRaises(ApiValueError) as ctx:
            self.client(return_models=True).deserialize(_Response({"destinationCountry": 5}), (ClassificationResponse,), True)
        self.assertIn("return_models=False", str(ctx.exception))


class TestRequestSerialization(unittest.TestCase):

    def test_pydantic_request_serializes_with_json_names(self):
        body = TariffSearchRequest.from_dict({
            "shipFrom": "CN",
            "destinationCountry": "US",
            "hsCode": "8471300100",
            "startDate": "2026-06-01",
            "section232Parameters": {"auto": "AUTO", "steel": {"percentage": 0.5, "coo": "CN"}},
        })
        self.assertEqual(ApiClient.sanitize_for_serialization(body), {
            "shipFrom": "CN",
            "destinationCountry": "US",
            "hsCode": "8471300100",
            "startDate": "2026-06-01",
            "section232Parameters": {"auto": "AUTO", "steel": {"percentage": 0.5, "coo": "CN"}},
        })


if __name__ == "__main__":
    unittest.main()
