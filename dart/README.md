# Country Languages API - Dart/Flutter Client

Country Languages lists the official languages of any country by its ISO code or English name. It returns the common country name, formal official name, an array of official languages with their ISO 639-3 codes, and the total language count.

[![pub package](https://img.shields.io/pub/v/apiverve_countrylanguages.svg)](https://pub.dev/packages/apiverve_countrylanguages)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This is the Dart/Flutter client for the [Country Languages API](https://apiverve.com/marketplace/countrylanguages?utm_source=dart&utm_medium=referral&utm_content=readme).

## Installation

Add this to your `pubspec.yaml`:

```yaml
dependencies:
  apiverve_countrylanguages: ^1.2.8
```

Then run:

```bash
dart pub get
# or for Flutter
flutter pub get
```

## Usage

```dart
import 'package:apiverve_countrylanguages/apiverve_countrylanguages.dart';

void main() async {
  final client = CountrylanguagesClient('YOUR_API_KEY');

  try {
    final response = await client.execute({
      'country': 'ZW'
    });

    print('Status: ${response.status}');
    print('Data: ${response.data}');
  } catch (e) {
    print('Error: $e');
  }
}
```

## Response

```json
{
  "status": "ok",
  "error": null,
  "data": {
    "country": "ZW",
    "name": "Zimbabwe",
    "officialName": "Republic of Zimbabwe",
    "officialLanguages": [
      "Chibarwe",
      "English",
      "Kalanga",
      "Khoisan",
      "Ndau",
      "Northern Ndebele",
      "Chewa",
      "Shona",
      "Sotho",
      "Tonga",
      "Tswana",
      "Tsonga",
      "Venda",
      "Xhosa",
      "Zimbabwean Sign Language"
    ],
    "officialLanguageCount": 15,
    "officialLanguageCodes": [
      "bwg",
      "eng",
      "kck",
      "khi",
      "ndc",
      "nde",
      "nya",
      "sna",
      "sot",
      "toi",
      "tsn",
      "tso",
      "ven",
      "xho",
      "zib"
    ]
  }
}
```

## API Reference

- **API Home:** [Country Languages API](https://apiverve.com/marketplace/countrylanguages?utm_source=dart&utm_medium=referral&utm_content=readme)
- **Documentation:** [docs.apiverve.com/ref/countrylanguages](https://docs.apiverve.com/ref/countrylanguages?utm_source=dart&utm_medium=referral&utm_content=readme)

## Authentication

All requests require an API key. Get yours at [apiverve.com](https://apiverve.com?utm_source=dart&utm_medium=referral&utm_content=readme).

## License

MIT License - see [LICENSE](LICENSE) for details.

---

Built with Dart for [APIVerve](https://apiverve.com?utm_source=dart&utm_medium=referral&utm_content=readme)
