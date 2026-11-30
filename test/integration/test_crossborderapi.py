"""Integration tests for the Cross-Border Trade API (CrossBorder V1).

Requires BEARER_TOKEN_CROSSBORDER. CROSSBORDER_ENVIRONMENT selects the target
(sandbox | qa | dev | production) and defaults to sandbox.
"""
import os
import unittest
import uuid

from dotenv import load_dotenv

from Avalara.SDK.configuration import Configuration
from Avalara.SDK.api_client import ApiClient
from Avalara.SDK.exceptions import ApiException

from Avalara.SDK.api.CrossBorder.V1.country_of_origin_api import CountryOfOriginApi
from Avalara.SDK.api.CrossBorder.V1.descriptions_api import DescriptionsApi
from Avalara.SDK.api.CrossBorder.V1.duties_and_taxes_api import DutiesAndTaxesApi
from Avalara.SDK.api.CrossBorder.V1.hs_classification_api import HSClassificationApi
from Avalara.SDK.api.CrossBorder.V1.price_estimates_api import PriceEstimatesApi
from Avalara.SDK.api.CrossBorder.V1.restrictions_api import RestrictionsApi
from Avalara.SDK.api.CrossBorder.V1.screenings_api import ScreeningsApi
from Avalara.SDK.api.CrossBorder.V1.tariff_search_api import TariffSearchApi
from Avalara.SDK.api.CrossBorder.V1.weight_estimates_api import WeightEstimatesApi

from Avalara.SDK.models.CrossBorder.V1.calculation_request import CalculationRequest
from Avalara.SDK.models.CrossBorder.V1.classification_request import ClassificationRequest
from Avalara.SDK.models.CrossBorder.V1.coo_prediction_request import CooPredictionRequest
from Avalara.SDK.models.CrossBorder.V1.description_enhance_request import DescriptionEnhanceRequest
from Avalara.SDK.models.CrossBorder.V1.price_prediction_request import PricePredictionRequest
from Avalara.SDK.models.CrossBorder.V1.restriction_request import RestrictionRequest
from Avalara.SDK.models.CrossBorder.V1.screening_request import ScreeningRequest
from Avalara.SDK.models.CrossBorder.V1.tariff_search_request import TariffSearchRequest
from Avalara.SDK.models.CrossBorder.V1.weight_prediction_request import WeightPredictionRequest

AVALARA_CLIENT = "SdkIntegrationTests; 1.0"
ADDRESS = {"addressRaw": "10 Example Square, London, EC2A 1AF", "countryCode": "GB"}


class TestCrossBorderApi(unittest.TestCase):
    """CrossBorder V1 integration tests"""

    def setUp(self):
        load_dotenv()
        configuration = Configuration(
            environment=os.getenv("CROSSBORDER_ENVIRONMENT", "sandbox").lower(),
            access_token=os.getenv("BEARER_TOKEN_CROSSBORDER"),
            return_models=True,
        )
        self.api_client = ApiClient(configuration)

    def tearDown(self):
        pass

    @staticmethod
    def headers():
        return {"x_correlation_id": str(uuid.uuid4()), "x_avalara_client": AVALARA_CLIENT}

    def test_classify_product(self):
        api = HSClassificationApi(self.api_client)
        request = ClassificationRequest.from_dict({
            "title": "Cotton dress",
            "description": "Women's sleeveless knee-length dress, 95% cotton, knitted jersey",
            "destinationCountry": "US",
            "categoryPaths": ["Apparel > Women > Dresses"],
        })
        result = api.classify_product(request, **self.headers())
        assert result.destination_country == "US"
        assert len(result.predictions) > 0

    def test_calculate_landed_cost(self):
        api = DutiesAndTaxesApi(self.api_client)
        request = CalculationRequest.from_dict({
            "destinationCountry": "US",
            "destinationRegion": "NY",
            "shipFrom": "CN",
            "currency": "USD",
            "shippingCost": "25.00",
            "items": [{
                "hsCode": "8471300100",
                "quantity": 1,
                "unitValue": "899.00",
                "countryOfOrigin": "CN",
                "commodity": {"title": "Laptop"},
            }],
        })
        result = api.calculate_landed_cost(request, **self.headers())
        assert result.currency == "USD"
        assert len(result.items) > 0
        assert result.cost_components is not None

    def test_check_restrictions(self):
        api = RestrictionsApi(self.api_client)
        request = RestrictionRequest.from_dict({
            "destinationCountry": "US",
            "countryOfOrigin": "IN",
            "hsCode": "0306170041",
            "commodity": {"title": "Frozen peeled farmed whiteleg shrimp"},
        })
        result = api.check_restrictions(request, **self.headers())
        assert result.restrictions is not None

    def test_screen_parties(self):
        api = ScreeningsApi(self.api_client)
        request = ScreeningRequest.from_dict({
            "parties": [
                {"name": "Oliver Carter", "partyType": "person", "country": "GB", "addresses": [ADDRESS]},
                {"name": "Example Logistics Ltd", "partyType": "org", "country": "GB", "addresses": [ADDRESS]},
            ],
        })
        result = api.screen_parties(request, **self.headers())
        assert result.decision is not None
        assert len(result.results) == 2

    def test_predict_country_of_origin(self):
        api = CountryOfOriginApi(self.api_client)
        request = CooPredictionRequest.from_dict({
            "commodity": {
                "title": "Espresso machine",
                "description": "Electric pump espresso machine, 15 bar, with steam wand, household use",
            },
        })
        result = api.predict_country_of_origin(request, **self.headers())
        assert len(result.predictions) > 0

    def test_predict_price(self):
        api = PriceEstimatesApi(self.api_client)
        request = PricePredictionRequest.from_dict({
            "commodity": {
                "title": "Wireless earbuds",
                "description": "True wireless Bluetooth earbuds with charging case and noise cancellation",
            },
            "destinationCountry": "US",
            "currency": "USD",
        })
        result = api.predict_price(request, **self.headers())
        assert result.currency == "USD"
        assert result.price_range.min is not None
        assert result.price_range.max is not None

    def test_predict_weight(self):
        api = WeightEstimatesApi(self.api_client)
        request = WeightPredictionRequest.from_dict({
            "commodity": {"title": "Laptop", "description": "14-inch laptop with aluminum chassis"},
            "unit": "kg",
        })
        result = api.predict_weight(request, **self.headers())
        assert result.unit == "kg"
        assert result.weight_range is not None

    def test_enhance_description(self):
        api = DescriptionsApi(self.api_client)
        request = DescriptionEnhanceRequest.from_dict({
            "title": "Cotton dress",
            "description": "dress cotton womens knee length",
        })
        result = api.enhance_description(request, **self.headers())
        assert result.enhanced_description

    def test_search_tariffs(self):
        api = TariffSearchApi(self.api_client)
        request = TariffSearchRequest.from_dict({
            "shipFrom": "VN",
            "destinationCountry": "MY",
            "countryOfOrigin": "VN",
            "hsCode": "7210702900",
            "title": "Coated steel sheet",
        })
        result = api.search_tariffs(request, **self.headers())
        assert len(result) > 0
        assert result[0].destination_country == "MY"

    def test_search_tariffs_reversed_date_window_returns_400(self):
        api = TariffSearchApi(self.api_client)
        request = TariffSearchRequest.from_dict({
            "shipFrom": "CN",
            "destinationCountry": "US",
            "hsCode": "8471300100",
            "startDate": "2026-06-01",
            "endDate": "2026-01-01",
        })
        with self.assertRaises(ApiException) as ctx:
            api.search_tariffs(request, **self.headers())
        assert ctx.exception.status == 400


if __name__ == '__main__':
    unittest.main()
