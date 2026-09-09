from app.services.ingestion_service import IngestionService

service = IngestionService(papers_path=r"D:\Lit\LitAgentAi\data\papers")
result = service.ingest()
print(result)
