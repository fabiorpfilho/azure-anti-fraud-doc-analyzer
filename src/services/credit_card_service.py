from azure.core.credentials import AzureKeyCredential
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest
from utils.config import Config


def analize_credit_card(card_url):
    try:
        credential = AzureKeyCredential(Config.KEY)
        document_client = DocumentIntelligenceClient(Config.ENDPOINT, credential)

        poller = document_client.begin_analyze_document(
            "prebuilt-creditCard",
            AnalyzeDocumentRequest(url_source=card_url)
        )

        result = poller.result()
        print("Resultado: ", result)
        for document in result.documents:
            fields = document.get("fields", {})

            return {
                "card_name": fields.get("CardHolderName", {}).get("content"),
                "card_number": fields.get("CardNumber", {}).get("content"),
                "expiration_date": fields.get("ExpirationDate", {}).get("content"),
                "bank_name": fields.get("IssuingBank", {}).get("content"),
            }

    except Exception as e:
        print(f"Error occurred while analyzing credit card: {e}")
        return None