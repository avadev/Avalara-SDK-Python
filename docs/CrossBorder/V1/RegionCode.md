# RegionCode

ISO 3166-2 subdivision code without the country prefix — `QC`, not `CA-QC`.  The enum is the closed set of Canadian provinces and territories plus US states and the District of Columbia. US outlying territories (`PR`, `VI`, `GU`, `AS`, `MP`) are not included; they operate separate tax regimes and are out of scope.  No code is shared between the two countries, but validity is still country-dependent: for a `US` or `CA` destination the value must be one of that country's codes, matched case-insensitively and ignoring surrounding spaces (`on` is read as `ON`). Anything else is rejected with `400 invalidDestinationRegion` — the other country's code (`NY` with `CA`), a country-prefixed code (`CA-ON`), or an unknown one. The enum alone cannot express that constraint, so it is enforced server-side. For any other destination the field must be absent; see `destinationRegion`. 

## Enum

* `AB` (value: `'AB'`)

* `BC` (value: `'BC'`)

* `MB` (value: `'MB'`)

* `NB` (value: `'NB'`)

* `NL` (value: `'NL'`)

* `NS` (value: `'NS'`)

* `NT` (value: `'NT'`)

* `NU` (value: `'NU'`)

* `ON` (value: `'ON'`)

* `PE` (value: `'PE'`)

* `QC` (value: `'QC'`)

* `SK` (value: `'SK'`)

* `YT` (value: `'YT'`)

* `AL` (value: `'AL'`)

* `AK` (value: `'AK'`)

* `AZ` (value: `'AZ'`)

* `AR` (value: `'AR'`)

* `CA` (value: `'CA'`)

* `CO` (value: `'CO'`)

* `CT` (value: `'CT'`)

* `DE` (value: `'DE'`)

* `DC` (value: `'DC'`)

* `FL` (value: `'FL'`)

* `GA` (value: `'GA'`)

* `HI` (value: `'HI'`)

* `ID` (value: `'ID'`)

* `IL` (value: `'IL'`)

* `IN` (value: `'IN'`)

* `IA` (value: `'IA'`)

* `KS` (value: `'KS'`)

* `KY` (value: `'KY'`)

* `LA` (value: `'LA'`)

* `ME` (value: `'ME'`)

* `MD` (value: `'MD'`)

* `MA` (value: `'MA'`)

* `MI` (value: `'MI'`)

* `MN` (value: `'MN'`)

* `MS` (value: `'MS'`)

* `MO` (value: `'MO'`)

* `MT` (value: `'MT'`)

* `NE` (value: `'NE'`)

* `NV` (value: `'NV'`)

* `NH` (value: `'NH'`)

* `NJ` (value: `'NJ'`)

* `NM` (value: `'NM'`)

* `NY` (value: `'NY'`)

* `NC` (value: `'NC'`)

* `ND` (value: `'ND'`)

* `OH` (value: `'OH'`)

* `OK` (value: `'OK'`)

* `OR` (value: `'OR'`)

* `PA` (value: `'PA'`)

* `RI` (value: `'RI'`)

* `SC` (value: `'SC'`)

* `SD` (value: `'SD'`)

* `TN` (value: `'TN'`)

* `TX` (value: `'TX'`)

* `UT` (value: `'UT'`)

* `VT` (value: `'VT'`)

* `VA` (value: `'VA'`)

* `WA` (value: `'WA'`)

* `WV` (value: `'WV'`)

* `WI` (value: `'WI'`)

* `WY` (value: `'WY'`)

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


