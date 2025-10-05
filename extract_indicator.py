"""
===============================================================================
Project       : Intelligent Search Engine
Module        : extract_indicator.py
Description   : This script uses Azure Conversational Language Understanding
                (CLU) to extract the main indicator from the user's query based
                on a trained model.
===============================================================================
Author        : Apoorv Pal
Created On    : 2024-03-05
Last Modified : 2025-03-01
Modified By   : Apoorv Pal
Version       : 1.2.1
Dependencies  : os, dotenv, azure-ai-language-conversations
Status        : Production
===============================================================================
Change Log:
-------------------------------------------------------------------------------
Date        Author        Description
----------  ------------- -----------------------------------------------
2024-03-05  Apoorv Pal    Initial version for indicator extraction.
2024-08-10  Apoorv Pal    Improved handling of CLU result parsing.
2025-03-01  Apoorv Pal    Added more detailed comments and logging placeholders.
===============================================================================
"""
import os
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.ai.language.conversations import ConversationAnalysisClient


def extract_indicator(query):
    # [START analyze_conversation_app]
    # import libraries

    # query = input()

    # get secrets
    load_dotenv()
    clu_endpoint = os.environ["AZURE_CONVERSATIONS_ENDPOINT"]
    clu_key = os.environ["AZURE_CONVERSATIONS_KEY"]
    project_name = os.environ["AZURE_CONVERSATIONS_PROJECT_NAME"]
    deployment_name = os.environ["AZURE_CONVERSATIONS_DEPLOYMENT_NAME"]

    indicator = ()

    # analyze query
    client = ConversationAnalysisClient(clu_endpoint, AzureKeyCredential(clu_key))
    with client:
        # query = "I want to know the diabetes cases in France in 2013"
        result = client.analyze_conversation(
            task={
                "kind": "Conversation",
                "analysisInput": {
                    "conversationItem": {
                        "participantId": "1",
                        "id": "1",
                        "modality": "text",
                        "language": "en",
                        "text": query
                    },
                    "isLoggingEnabled": False
                },
                "parameters": {
                    "projectName": project_name,
                    "deploymentName": deployment_name,
                    "verbose": True
                }
            }
        )

    # view result
    # print(f"query: {result['result']['query']}")
    # print(f"project kind: {result['result']['prediction']['projectKind']}\n")

    # print(f"top intent: {result['result']['prediction']['topIntent']}")
    # print(f"category: {result['result']['prediction']['intents'][0]['category']}")
    # print(f"confidence score: {result['result']['prediction']['intents'][0]['confidenceScore']}\n")

    #print("entities:")
    for entity in result['result']['prediction']['entities']:
        # print(entity)
        # print(f"\ncategory: {entity['category']}")
        # print(f"text: {entity['text']}")
        # print(f"confidence score: {entity['confidenceScore']}")
        if entity['category'] == 'indicator':
            indicator = entity['text']
        if "resolutions" in entity:
        #    print("resolutions")
            for resolution in entity['resolutions']:
                print(f"kind: {resolution['resolutionKind']}")
                print(f"value: {resolution['value']}")
        if "extraInformation" in entity:
        #    print("extra info")
            for data in entity['extraInformation']:
                print(f"kind: {data['extraInformationKind']}")
                if data['extraInformationKind'] == "ListKey":
                    print(f"key: {data['key']}")
                if data['extraInformationKind'] == "EntitySubtype":
                    print(f"value: {data['value']}")

    # [END analyze_conversation_app]
    # print(indicator)
    return indicator

if __name__ == '__main__':
    extract_indicator()