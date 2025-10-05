"""
===============================================================================
Project       : Intelligent Search Engine
Module        : sample_simple_query.py
Description   : This script queries the Azure Cognitive Search index to find
                the indicator name and code based on a simple text search string.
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
2024-04-12  Apoorv Pal    Initial version for querying indicators.
2024-10-20  Apoorv Pal    Optimized search parameters for better accuracy.
2025-01-25  Apoorv Pal    Handled cases with no search results.
===============================================================================
"""
import os
from dotenv import load_dotenv

load_dotenv()
service_endpoint = os.getenv("AZURE_SEARCH_SERVICE_ENDPOINT")
index_name = os.getenv("AZURE_SEARCH_INDEX_NAME")
key = os.getenv("AZURE_SEARCH_API_KEY")

def simple_text_query(str):
    # [START simple_query]
    from azure.core.credentials import AzureKeyCredential
    from azure.search.documents import SearchClient

    search_client = SearchClient(service_endpoint, index_name, AzureKeyCredential(key))

    # print(str)

    results = search_client.search(search_text=str, top=1000)

    for result in results:
        # print(result['IndicatorName'])
        # print(result['IndicatorCode'])
        indname = result['IndicatorName']
        indcode = result['IndicatorCode']

    # print(indname)
    # print(indcode)

    return indname, indcode

if __name__ == '__main__':
    simple_text_query()