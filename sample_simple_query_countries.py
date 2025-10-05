"""
===============================================================================
Project       : Intelligent Search Engine
Module        : sample_simple_query_countries.py
Description   : This script queries the Azure Cognitive Search index to find
                the country name and code based on a simple text search string.
===============================================================================
Author        : Apoorv Pal
Created On    : 2024-04-12
Last Modified : 2025-01-25
Modified By   : Apoorv Pal
Version       : 1.1.0
Dependencies  : os, dotenv, azure-search-documents
Status        : Production
===============================================================================
Change Log:
-------------------------------------------------------------------------------
Date        Author        Description
----------  ------------- -----------------------------------------------
2024-04-12  Apoorv Pal    Initial version for querying countries.
2024-10-22  Apoorv Pal    Improved result parsing for country data.
2025-01-25  Apoorv Pal    Standardized environment variable loading.
===============================================================================
"""
import os
from dotenv import load_dotenv

load_dotenv()
service_endpoint = os.getenv("AZURE_SEARCH_SERVICE_ENDPOINT")
index_name = os.getenv("AZURE_SEARCH_INDEX_NAME")
key = os.getenv("AZURE_SEARCH_API_KEY")

def simple_text_query_countries(str):
    # [START simple_query]
    from azure.core.credentials import AzureKeyCredential
    from azure.search.documents import SearchClient

    search_client = SearchClient(service_endpoint, index_name, AzureKeyCredential(key))

    results = search_client.search(search_text=str)

    for result in results:
        countryname = result['Title']
        countrycode = result['Code']

    # print(countryname)
    # print(countrycode)

    return countryname, countrycode

if __name__ == '__main__':
    simple_text_query_countries()