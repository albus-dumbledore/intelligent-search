# Intelligent Search

An intelligent search system that uses Azure Cognitive Services to extract health indicators, countries, and time periods from natural language queries and retrieve data from the WHO Global Health Observatory (GHO) API.

## Features

- Natural language query processing for health data
- Automatic extraction of:
  - Health indicators (e.g., "cholera fatality rate", "fertility rate")
  - Geographic locations (countries)
  - Time dimensions (years)
- Integration with WHO GHO API for data retrieval
- Azure Cognitive Services powered entity recognition

## Prerequisites

- Python 3.7+
- Azure subscription with the following services:
  - Azure Cognitive Search
  - Azure AI Language Service (with CLU - Conversational Language Understanding)
  - Azure Storage Account

## Installation

1. Clone the repository:
```bash
git clone https://github.com/albus-dumbledore/intelligent-search.git
cd who-intelligent-search
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up environment variables:
   - Copy `.env.example` to `.env`
   - Fill in your Azure service credentials

## Azure Services Setup

### 1. Azure AI Language Service

Create an Azure AI Language Service resource and note your endpoint and API key.

#### Conversational Language Understanding (CLU)

1. Go to [Language Studio](https://language.cognitive.azure.com/)
2. Create a new CLU project
3. Import the schema from `who-intelligent-search-clu-schema.json`
4. Train and deploy your model
5. Update `.env` with your project name and deployment name

### 2. Azure Cognitive Search

1. Create an Azure Cognitive Search service
2. Create a container in Azure Blob Storage with three folders:
   - `countries/` (upload `countries.json`)
   - `dimensions/` (upload `dimensionslist.json`)
   - `indicators/` (upload `indicatorslist.json`)

3. Use the "Import Data" wizard in Azure Portal:
   - Select Blob Storage as data source
   - Point to your container
   - Create index with fields marked as "Retrievable" and "Filterable"
   - Create and run the indexer

4. Update `.env` with your search endpoint, API key, and index name

## Usage

Run the main script:

```bash
python test.py
```

Enter a natural language query when prompted, such as:
- "What was the cholera fatality rate in Norway in 1989?"
- "I want to know the fertility rate for women in Mali in 2016"
- "How many cases of cholera were reported in Chile in 1997?"

The system will:
1. Extract the indicator, country, and year from your query
2. Search for the appropriate codes
3. Query the WHO GHO API
4. Return the requested data

## Project Structure

```
├── extract_indicator.py          # CLU-based indicator extraction
├── recognize_entities.py         # Entity recognition for location and time
├── sample_simple_query.py        # Search for indicator codes
├── sample_simple_query_countries.py  # Search for country codes
├── query_multi_results.py        # Handle multiple search results
├── test.py                       # Main application script
├── countries.json                # Country reference data
├── dimensionslist.json           # Dimensions reference data
├── indicatorslist.json           # Health indicators reference data
├── who-intelligent-search-clu-schema.json  # CLU training schema
└── requirements.txt              # Python dependencies
```

## Configuration

All configuration is done through environment variables in the `.env` file:

```env
AZURE_CONVERSATIONS_ENDPOINT=your-language-service-endpoint
AZURE_CONVERSATIONS_KEY=your-language-service-key
AZURE_CONVERSATIONS_PROJECT_NAME=your-clu-project-name
AZURE_CONVERSATIONS_DEPLOYMENT_NAME=your-clu-deployment-name
AZURE_SEARCH_SERVICE_ENDPOINT=your-search-endpoint
AZURE_SEARCH_INDEX_NAME=your-index-name
AZURE_SEARCH_API_KEY=your-search-api-key
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Data sourced from WHO Global Health Observatory (GHO)
- Powered by Azure Cognitive Services

## Disclaimer

This is an educational/demonstration project. For production use, ensure proper error handling, security measures, and compliance with data usage policies.
