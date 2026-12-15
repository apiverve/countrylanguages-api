# Country Languages API - PHP Package

Country Languages lists the official languages of any country by its ISO code or English name. It returns the common country name, formal official name, an array of official languages with their ISO 639-3 codes, and the total language count.

## Installation

Install via Composer:

```bash
composer require apiverve/countrylanguages
```

## Getting Started

Get your API key at [APIVerve](https://apiverve.com)

### Basic Usage

```php
<?php

require_once 'vendor/autoload.php';

use APIVerve\Countrylanguages\Client;

// Initialize the client
$client = new Client('YOUR_API_KEY');

// Make a request
$response = $client->execute(['country' => 'ZW']);

// Print the response
print_r($response);
```


### Error Handling

```php
use APIVerve\Countrylanguages\Client;
use APIVerve\Countrylanguages\Exceptions\APIException;
use APIVerve\Countrylanguages\Exceptions\ValidationException;

try {
    $response = $client->execute(['country' => 'ZW']);
    print_r($response['data']);
} catch (ValidationException $e) {
    echo "Validation error: " . implode(', ', $e->getErrors());
} catch (APIException $e) {
    echo "API error: " . $e->getMessage();
    echo "Status code: " . $e->getStatusCode();
}
```

### Debug Mode

```php
// Enable debug logging
$client = new Client(
    apiKey: 'YOUR_API_KEY',
    debug: true
);
```

## Example Response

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

## Requirements

- PHP 7.4 or higher
- Guzzle HTTP client

## Documentation

For more information, visit the [API Documentation](https://docs.apiverve.com/ref/countrylanguages?utm_source=packagist&utm_medium=referral&utm_content=readme).

## Support

- Website: [https://apiverve.com/marketplace/countrylanguages?utm_source=php&utm_medium=referral&utm_content=readme](https://apiverve.com/marketplace/countrylanguages?utm_source=php&utm_medium=referral&utm_content=readme)
- Email: hello@apiverve.com

## License

This package is available under the [MIT License](LICENSE).
