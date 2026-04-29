class IngestionWorker:

    def process(self, file_path: str, orchestrator):

        return orchestrator.run(file_path)
