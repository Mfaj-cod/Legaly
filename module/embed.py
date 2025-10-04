from langchain_ollama import OllamaEmbeddings

class EV:
    def __init__(self):
        self.model = "mxbai-embed-large"
        self.embeddings = OllamaEmbeddings(model=self.model)
        
    def embed(self, text: str):
        # embed_documents expects a list → returns a list of embeddings
        embedded = self.embeddings.embed_documents([text])
        return embedded[0]
