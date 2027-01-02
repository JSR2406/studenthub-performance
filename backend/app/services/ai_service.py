"""Assistant unavailable until owner-scoped, grounded context is verified."""
class AIService:
    async def generate_summary(self, text):
        raise RuntimeError("AI summary is unavailable")
    async def answer_question(self, question, context):
        raise RuntimeError("AI answer is unavailable")
    async def run_agent(self, query):
        raise RuntimeError("AI agent is unavailable")

ai_service = AIService()
