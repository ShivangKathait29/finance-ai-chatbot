import google.generativeai as genai
from langchain_core.prompts import PromptTemplate

class FinancialChatbot:
    def __init__(self, df_alloc, df_financial, api_key, model_name="gemini-flash-latest"):
        self.df_alloc = df_alloc
        self.df_financial = df_financial

        # Configure Gemini with your key
        genai.configure(api_key=api_key)

        # Use the correct model that exists in your account
        self.model = genai.GenerativeModel(model_name)

        # Build the prompt template
        self.prompt = self._build_prompt()

    def _build_prompt(self):
        return PromptTemplate.from_template(
            """
            You are a financial advisor assistant.

            Portfolio Data:
            {portfolio}

            Target Allocations:
            {alloc}

            User question:
            {question}

            Provide a clear, accurate financial answer.
            """
        )

    def generate_response(self, question):
        data = {
            "portfolio": self.df_financial.to_string(),
            "alloc": self.df_alloc.to_string(),
            "question": question,
        }

        final_prompt = self.prompt.format(**data)

        response = self.model.generate_content(final_prompt)

        return response.text, None, None
