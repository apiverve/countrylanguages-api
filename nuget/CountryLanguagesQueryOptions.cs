using System;
using System.Collections.Generic;
using System.Text;
using Newtonsoft.Json;

namespace APIVerve.API.CountryLanguages
{
    /// <summary>
    /// Query options for the Country Languages API
    /// </summary>
    public class CountryLanguagesQueryOptions
    {
        /// <summary>
        /// The country: a 2-letter ISO code (e.g., ZW), a 3-letter code, UK, or an English name (Zimbabwe)
        /// </summary>
        [JsonProperty("country")]
        public string Country { get; set; }
    }
}
